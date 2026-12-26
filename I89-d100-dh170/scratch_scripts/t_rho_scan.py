import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-89hb/solver/inner_conv")
import numpy as np, far_weighted as fw, far_weighted_whole as W
C = "/home/nathan/Source/out-89hb/c/c90_73_90_100.npz"; M = 33; sg = np.arange(0.0, 0.62, 0.02); d2s = {90.0: 0.16192, 45.0: 0.16301}
for r, fn in ((0.035, "run_rho_0.035.json"), (0.04, "run_M33_M2_109b.json"), (0.045, "run_rho_0.045.json"), (0.05, "run_rho_0.05.json")):
    fl = fw.Fields(C, r, 130, 90)
    for o in json.load(open(fn)):
        ops = [fw.bound_high(fl, 90, 2.0, o["J0"], sigma=g, kind="H", jh=0)["Op"] for g in sg]
        d = float(np.sqrt(o["dN"] ** 2 + d2s[o["J0"]] ** 2 + o["dH"] ** 2)); first = None; row = []
        for M2 in range(103, 260, 6):
            k = M2 + 1 - M; bQ = o["a_dag"] * np.sqrt(2) * min(op * np.exp(-g * k) for op, g in zip(ops, sg)); b = float(np.hypot(o["bN"], bQ))
            lt = W.lam_test(o["a"], b, o["c"], d)
            if lt["ok"] and first is None: first = (M2, lt["Zmax"], bQ)
        print(f"r {r} J0 {o['J0']:g}: a_dag {o['a_dag']:.3g} bN {o['bN']:.3f} c {o['c']:.4f} d {d:.3f} (dH {o['dH']:.3f}); first M2 (step 6) that closes: {first}", flush=True)
