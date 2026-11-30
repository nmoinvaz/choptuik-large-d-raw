"""#1129, step 1 at D 2e4, inference (ii) (criteria: ../README.md, "Band 1 at D 2e4 by inference"): hp's band at x_l,
H = max over the horizon block of |F(ks = N) - F(ks of the state)|, the residual's change when the horizon series stops
at order N, where band 1 begins. I1088-mac-a's ks_scan.py (#1126's D 1e4 measurement) with M, kfreeze, kt, kc, segs and
the Moebius a taken from the state; the held offset (form_s.HeldS) is a constant and cancels in the difference, so the
plain solver is used.
    ks_band.py STATE PARTS THREADS [--ks=N,REF] [--mob=A] [--json=OUT.json]
Default ks: N = (D - 2)/2 and the state's ks; default a: the state's (--mob for a state whose own ks is below N). PARTS 4 (qd) or 8 (od). Exit 0; the numbers are printed."""
import sys
import json
import time

import numpy as np

sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
from mpmath import mp  # noqa: E402

from form_s import blocks_s, make_solver_s  # noqa: E402
from octo_corrector import load_o  # noqa: E402


def opt(name, dflt):
    return next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{name}=")), dflt)


def main():
    pos = [x for x in sys.argv[1:] if not x.startswith("--")]
    path, parts, thr = pos[0], int(pos[1]), int(pos[2])
    z8, meta = load_o(path)
    with mp.workdps(60):
        Dt = mp.mpf(meta["D_str"])
    M, nodes = int(meta["M"]), list(meta["nodes"])
    K = len(nodes)
    N = int(round((float(Dt) - 2) / 2))
    kss = [int(k) for k in opt("ks", f"{N},{meta['ks']}").split(",")]
    mob = float(opt("mob", meta["hmob"]))
    print(f"D {float(Dt):g} (N {N}), state {path.split('/')[-1]}, M {M}, {K} nodes, x_l {nodes[-1]}, a {mob} (state's {meta['hmob']}), "
          f"kfreeze {meta['kfreeze']}, its ks {meta['ks']}; {parts} parts, {thr} threads", flush=True)
    res = {}
    for ks in kss:
        s = make_solver_s(Dt, M, nodes, kt=int(meta["kt"]), kc=int(meta["kc"]), ks=ks, threads=thr,
                          kfreeze=int(meta["kfreeze"]), segs=meta["segs"], mob=mob)
        t0 = time.time()
        F = s.residual_s([np.ascontiguousarray(z8[q]) for q in range(parts)])
        res[ks] = (np.asarray(F[0]), np.asarray(F[1]), time.time() - t0, blocks_s(F, M, K))
    ref = kss[-1]
    r0, r1 = K * 3 * M, (K + 1) * 3 * M
    out = dict(state=path, D=float(Dt), N=N, M=M, xl=nodes[-1], a=mob, parts=parts, rows=[])
    for ks in kss:
        Fh, Fl, ts, b = res[ks]
        dv = (Fh - res[ref][0]) + (Fl - res[ref][1])
        d, dh = float(np.abs(dv).max()), float(np.abs(dv[r0:r1]).max())
        dout = float(np.abs(np.concatenate([dv[:r0], dv[r1:]])).max())
        out["rows"].append(dict(ks=ks, maxF=float(np.abs(Fh + Fl).max()), horizon=b[K], d_all=d, H=dh, d_outside=dout,
                                sec=ts))
        print(f"  ks {ks:6d}: max |F| {float(np.abs(Fh + Fl).max()):.3e}, horizon block {b[K]:.3e}; against ks {ref}: "
              f"horizon block {dh:.4e}, other rows {dout:.1e} ({ts:.1f} s)", flush=True)
    jo = opt("json", "")
    if jo:
        with open(jo, "w") as fh:
            json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
