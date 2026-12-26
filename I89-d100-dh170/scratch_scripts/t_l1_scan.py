import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-89hb/solver/inner_conv")
import numpy as np, far_weighted as fw, far_weighted_whole as W
o = json.load(open("run_M33_s0.json"))[0]; fl = fw.Fields("/home/nathan/Source/out-89hb/c/c90_73_90_100.npz", 0.04, 130, 90)
sg = np.arange(0.0, 0.31, 0.02); ops = [fw.bound_high(fl, 90, 0.0, 90.0, sigma=g, kind="l1", jh=0)["Op"] for g in sg]
print("Op l1", dict(zip(np.round(sg, 2).tolist(), [float(f"{v:.4g}") for v in ops])))
dH = fw.bound_high(fl, 90, 0.0, 90.0, kind="l1")["Op"]; d2 = 0.159067
for k in range(60, 211, 15):
    v = [o["a_dag_l1"] * op * np.exp(-g * k) for op, g in zip(ops, sg)]; i = int(np.argmin(v)); bQ = v[i]; b = bQ + o["bN"]
    d = max(o["dN"], d2, dH); lt = W.lam_test(o["a"], b, o["c"], d)
    print(f"k {k}: bQ {bQ:.3g} at sigma {sg[i]:.2f}, b {b:.3g}, d {d:.3f}, closes {lt['ok']}, Zsum {lt['Zsum']:.3f}")
