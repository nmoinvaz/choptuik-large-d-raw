"""det M's pivots at a sample of a stored evaluation file's lambda, by the modecount_cx of one hp checkout.

    python3 -I sample_evals.py HPDIR STATE.npz EVALS.jsonl OUT.npz [--M=N] [--kf=K|none] [--n=8] [--fmax=1e-15]
                               [--threads=1] [--mutate=dmat] [--points=RE,IM:RE,IM...]

HPDIR is an hp checkout with its modecount_cx built (hp/modecount_build.sh); its modecount_common.setup sets the state
up as modecount_check.py and modecount_circle.py do. n of the evaluations (spread over the file as modecount_check's
check 5 spreads them) are factored again by mode_pivots (multidouble's clu_pivots). OUT.npz holds, per point,
head = (ln|det|, arg det, min |u_kk|, max |u_kk|) as computed here and as stored, and every pivot's ln|u_kk|, arg u_kk
and row. --mutate=dmat moves the differentiation matrix's largest entry of row 0 by one ulp of its high part first
--points takes exactly those stored points. (the control: the points must then differ from an unmutated run, and from the stored ones).
"""
import json
import os
import sys
import time

import numpy as np

hp = os.path.abspath(sys.argv[1])
sys.path.insert(0, hp)
os.chdir(hp)
from modecount_common import setup  # noqa: E402
import modecount_cx  # noqa: E402


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "1") for a in sys.argv[1:] if a.startswith("--"))
    state, evals, out = args[1:4]
    kf = opts.get("kf", "default")
    kf = None if kf == "none" else (kf if kf == "default" else int(kf))
    log = lambda m: print(m, flush=True)  # noqa: E731
    st = setup(state, M=int(opts["M"]) if "M" in opts else None, threads=int(opts.get("threads", 1)), kf=kf,
               fmax=float(opts.get("fmax", 1e-15)), log=log)
    if opts.get("mutate") == "dmat":
        from hpkernel.driver import dmat_odd
        from modecount_pivots import csolver
        j = int(np.argmax(np.abs(np.asarray(dmat_odd(st.M)[0])[0])))
        st.c = csolver(st, 1, (0, j), 1, "hi")
        log(f"--mutate=dmat: dmat[0, {j}] one ulp of its high part up")
    ev = [json.loads(line) for line in open(evals)]
    n = min(int(opts.get("n", 8)), len(ev))
    if "points" in opts:
        want = [tuple(float(x) for x in p.split(",")) for p in opts["points"].split(":")]
        have = {(e["re"], e["im"]): e for e in ev}
        pick = [have[p] for p in want]
    else:
        pick = [ev[i] for i in np.unique(np.linspace(0, len(ev) - 1, n).round().astype(int))]
    rec = dict(re=[], im=[], head=[], stored=[], lnu=[], argu=[], rows=[], sec=[])
    for e in pick:
        t = time.time()
        r = st.c.mode_pivots(st.zh, st.zl, float(e["re"]), float(e["im"]))
        rec["sec"].append(time.time() - t)
        rec["re"].append(e["re"])
        rec["im"].append(e["im"])
        rec["head"].append(r[:4])
        rec["stored"].append([e[k] for k in ("lnabs", "arg", "pmin", "pmax")])
        rec["lnu"].append(r[4])
        rec["argu"].append(r[5])
        rec["rows"].append(r[6])
        log(f"  lambda {e['re']!r}{e['im']:+}i: ln|det| {r[0]!r} (stored {e['lnabs']!r}), arg {r[1]!r} ({e['arg']!r}), "
            f"{rec['sec'][-1]:.1f} s")
    np.savez(out, re=rec["re"], im=rec["im"], head=np.array(rec["head"]), stored=np.array(rec["stored"]),
             lnu=np.array(rec["lnu"]), argu=np.array(rec["argu"]), rows=np.array(rec["rows"]),
             sec=np.array(rec["sec"]), meta=json.dumps(dict(hp=hp, module=modecount_cx.__file__, state=state, evals=evals,
                                                           M=st.M, kf=st.kf, D=st.D, F=st.F, mutate=opts.get("mutate"))))
    log(f"wrote {out}: {len(pick)} points of {len(ev)}")


main()
