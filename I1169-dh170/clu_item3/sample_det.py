"""det M at a sample of a stored evaluation file's lambda, by the mode_det of one hp checkout's modecount_cx.

    python3 -I sample_det.py HPDIR STATE.npz EVALS.jsonl OUT.json [--M=N] [--kf=K|none] [--n=8] [--fmax=1e-15] [--threads=1]
                              [--points=RE,IM:RE,IM...] [--pypath=DIR] [--seg=NODE:IDX:+1|-1|0] [--matrix]

For checkouts older than modecount_cx's mode_pivots (sample_evals.py needs it). The points are the ones sample_evals.py
takes (n of them spread over the file as modecount_check's check 5 spreads them). OUT.json holds, per point, the four
head floats of mode_det (ln|det|, arg det, min and max |u_kk|) and the stored evaluation's, as hex, whether each of the
four is equal in bits to the stored one, and the paths of the modules that ran. Exits 1 if any head float differs from the
stored one. --pypath puts DIR ahead of HPDIR on sys.path (an unpacked hpkernel wheel of the checkout's own commit, in place
of the venv's). --matrix also prints, per point, a SHA-256 of the four arrays of the CSolver's mode_matrix (float64 bytes).
--seg moves one end of the planned Taylor segments (node NODE, end IDX of `s.get_segs()`) one ulp up,
down or (0, the control) not at all after the plan is made, before M is built: how a plan that differs in the last bit (libm `powf` in `plan_path`) moves det M.
"""
import hashlib
import json
import os
import sys
import time

import numpy as np

hp = os.path.abspath(sys.argv[1])
sys.path.insert(0, hp)
for a in sys.argv[1:]:
    if a.startswith("--pypath="):
        sys.path.insert(0, os.path.abspath(a[9:]))
os.chdir(hp)
from modecount_common import setup  # noqa: E402
import modecount_cx  # noqa: E402
import hpkernel  # noqa: E402
import modecount_common as mc  # noqa: E402


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "1") for a in sys.argv[1:] if a.startswith("--"))
    state, evals, out = args[1:4]
    kf = opts.get("kf", "default")
    kf = None if kf == "none" else (kf if kf == "default" else int(kf))
    log = lambda m: print(m, flush=True)  # noqa: E731
    if "seg" in opts:
        node, idx, sign = (int(x) for x in opts["seg"].split(":"))
        plan = mc.build_solver

        def build_solver(meta, zh, zl, M, kf, threads=1):
            sv = plan(meta, zh, zl, M, kf, threads)
            segs = [[float(x) for x in n] for n in sv.get_segs()]
            old = segs[node][idx]
            segs[node][idx] = float(np.nextafter(old, old if sign == 0 else (np.inf if sign > 0 else -np.inf)))
            sv.set_segs(segs)
            log(f"  plan end [{node}][{idx}] {old!r} -> {segs[node][idx]!r}")
            return sv

        mc.build_solver = build_solver
    st = setup(os.path.abspath(state), M=int(opts["M"]) if "M" in opts else None,
               threads=int(opts.get("threads", 1)), kf=kf, fmax=float(opts.get("fmax", 1e-15)), log=log)
    ev = [json.loads(line) for line in open(evals)]
    n = min(int(opts.get("n", 8)), len(ev))
    if "points" in opts:
        have = {(e["re"], e["im"]): e for e in ev}
        pick = [have[tuple(float(x) for x in p.split(","))] for p in opts["points"].split(":")]
    else:
        pick = [ev[i] for i in np.unique(np.linspace(0, len(ev) - 1, n).round().astype(int))]
    rows = []
    for e in pick:
        t = time.time()
        r = st.det(float(e["re"]), float(e["im"]))
        sec = time.time() - t
        head = [float(x) for x in r[:4]]
        stored = [float(e[k]) for k in ("lnabs", "arg", "pmin", "pmax")]
        eq = [h.hex() == s.hex() for h, s in zip(head, stored)]
        row = dict(re=e["re"], im=e["im"], head=[h.hex() for h in head], stored=[s.hex() for s in stored], equal=eq,
                   d_arg=head[1] - stored[1], sec=sec)
        if "matrix" in opts:
            # the matrix det is taken of, as one hash: equal hashes on two machines leave only the elimination to differ
            mats = st.c.mode_matrix(st.zh, st.zl, float(e["re"]), float(e["im"]))
            row["matrix_sha256"] = hashlib.sha256(b"".join(np.asarray(a, dtype="<f8").tobytes() for a in mats)).hexdigest()
        rows.append(row)
        log(f"  lambda {e['re']!r}{e['im']:+}i: equal to stored {sum(eq)} of 4 {eq}, d ln|det| {head[0] - stored[0]:+.3e}, "
            f"d arg {head[1] - stored[1]:+.3e}, {sec:.1f} s")
        log(f"    arg det {head[1].hex()}  stored {stored[1].hex()}  ln|det| {head[0].hex()}  stored {stored[0].hex()}")
        log(f"    pmin {head[2].hex()}  stored {stored[2].hex()}  pmax {head[3].hex()}  stored {stored[3].hex()}")
        if "matrix" in opts:
            log(f"    matrix sha256 {row['matrix_sha256'][:16]}")
    bad = sum(4 - sum(r["equal"]) for r in rows)
    json.dump(dict(hp=hp, modecount_cx=modecount_cx.__file__, hpkernel=hpkernel.__file__, rows=rows, differing=bad, seg=opts.get("seg")),
              open(out, "w"))
    log(f"head floats differing from the stored: {bad} of {4 * len(rows)}")
    sys.exit(1 if bad else 0)


main()
