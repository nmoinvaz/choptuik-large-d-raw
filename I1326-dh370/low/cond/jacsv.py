#!/usr/bin/env python3
"""jacsv.py STATE... [--kfreeze=13] [--w=6] [--out=FILE.jsonl]: Jacobian of form S at a released state with D held fixed
(#1326). Drops the Delta column: sigma_min of dF/dz (all unknowns but Delta), and of the full square J with its weak
directions that carry Delta, and the Delta gain sum|dDelta/dF|. --mutate=scale multiplies Delta's gain by 1.1 and must fail
the check against the stored line (checked by jacsv_check.sh)."""
import json, os, sys, time
import numpy as np
import mpmath as mp
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326m/hp"))
from octo_corrector import load_o
from form_s import make_solver_s, weakest
from pinning import band_coeffs

args = [a for a in sys.argv[1:] if not a.startswith("--")]
o = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "1") for a in sys.argv[1:] if a.startswith("--"))
kf = int(o.get("kfreeze", 13))
for path in args:
    z8, meta = load_o(path)
    M, nodes = int(meta["M"]), list(meta["nodes"])
    with mp.workdps(60):
        D = mp.mpf(meta["D_str"])
    kw = dict(kt=meta.get("kt", 36), kc=meta["kc"], ks=meta["ks"], threads=int(o.get("threads", 2)), segs=meta["segs"],
              mob=meta.get("hmob", 0.0))
    s = make_solver_s(D, M, nodes, kfreeze=kf, **kw)
    t0 = time.time()
    from form_s import base_solver
    from multidouble import QDLu
    base, mu = base_solver(s)
    z = [np.ascontiguousarray(q) for q in z8[:4]]
    F = s.residual_s([np.ascontiguousarray(q) for q in z8])
    Fv = np.asarray(F[0]) + np.asarray(F[1])
    L = len(Fv)
    J = base.jacobian_s(z, mu)
    lu = QDLu(*[np.ascontiguousarray(np.asarray(J[q])) for q in range(4)])
    luT = QDLu(*[np.ascontiguousarray(np.asarray(J[q]).T) for q in range(4)])
    zero = np.zeros(L)
    pmin = pmax = float("nan")

    def solve(v, tr):
        x = (luT if tr else lu).solve(np.ascontiguousarray(v), zero, zero, zero)
        return np.asarray(x[0])
    eD = np.zeros(L)
    eD[-1] = 1.0
    g = solve(eD, True)
    gain = float(np.abs(g).sum()) * (1.1 if o.get("mutate") == "scale" else 1.0)
    ws = weakest(solve, L, int(o.get("w", 8)), 6, int(o.get("w2", 16)))
    rec = dict(D=float(D), kfreeze=kf, L=L, maxF=float(np.abs(Fv).max()), pmin=float(pmin), pmax=float(pmax), gain=gain,
               gain_max=float(np.abs(g).max()), sigma=[float(a) for a, _ in ws], dDelta_comp=[float(abs(x[-1])) for _, x in ws],
               Delta=meta.get("Delta", None), seconds=time.time() - t0, state=path)
    print(json.dumps(rec), flush=True)
    if "out" in o:
        open(o["out"], "a").write(json.dumps(rec) + "\n")
