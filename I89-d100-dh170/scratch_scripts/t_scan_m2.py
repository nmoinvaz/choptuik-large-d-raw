import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-89hb/solver/inner_conv")
import numpy as np, far_weighted as fw, far_weighted_whole as W
runs = json.load(open("run_M33_M2_109b.json")); fl = fw.Fields("/home/nathan/Source/out-89hb/c/c90_73_90_100.npz", 0.04, 130, 90)
sg = np.arange(0.0, 0.62, 0.02); M = 33
for o in runs:
    ops = [fw.bound_high(fl, 90, 2.0, o["J0"], sigma=g, kind="H", jh=0)["Op"] for g in sg]
    print("J0", o["J0"])
    for M2 in range(85, 141, 6):
        k = M2 + 1 - M; bQ = o["a_dag"] * np.sqrt(2) * min(op * np.exp(-g * k) for op, g in zip(ops, sg)); b = float(np.hypot(o["bN"], bQ))
        lt = W.lam_test(o["a"], b, o["c"], o["d"]); oo = dict(o, Zmax=lt["Zmax"]); n1, n3 = W.needed(oo)
        print(f"  M2 {M2} k {k} bQ {bQ:.3g} b {b:.3g} closes {lt['ok']} Z {lt['Zmax']:.3f} need {n1:.2e} need_sqrt3 {n3:.2e}")
