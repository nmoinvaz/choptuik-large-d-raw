"""E1 (hypothesis 1) and P-layout: the centre series of the stored (p1, c0, Delta) at x0 against node 0, and its tail.
Rules: REPORT.md sections E0 (P-layout) and E1. Usage: e1_series.py OUT.json"""
import json, sys, time
import numpy as np
sys.path.insert(0, "/home/sprite/out1217")
import lib1217 as L

RAW = "/home/sprite/raw1217"
STATES = [  # (label, path)
    ("M320 3.0425", "I1153-dh610/pilot/pilot_D3.0425_M320.npz"),
    ("M320 3.0400", "I1153-dh610/pilot/p5s_D3.0400_M320.npz"),
    ("M320 3.03875", "I1153-dh610/pilot/p5x_D3.038750_M320.npz"),
    ("M320 3.0350", "I1153-dh610/pilot/p5x_D3.0350_M320.npz"),
    ("M320 3.0325", "I1153-dh610/pilot/p5x_D3.0325_M320.npz"),
    ("M320 3.0310", "I1153-dh610/pilot/p5x_D3.0310_M320.npz"),
    ("M320 3.0300 fail", "I1153-dh610/pilot/p5x_D3.0300_M320_fail.npz"),
    ("M384 3.0425", "I1153-dh610/pilot/pilot_D3.0425_M384.npz"),
    ("M384 3.0380", "I1153-macm3/m384/q384_D3.0380_M384.npz"),
    ("M384 3.0360", "I1153-macm3/m384/q384_D3.0360_M384.npz"),
    ("M384 3.0330", "I1153-macm3/m384/q384_D3.0330_M384.npz"),
    ("M384 3.0300 fail", "I1153-macm3/m384/nonfinite_r2_q384_D3.0300_M384_fail.npz"),
]
KS = (16, 24, 32, 40)

def terms(ser, x0):
    """T_k = max over fields of sup |coef_k| x0^k"""
    return np.array([max(np.abs(F[k]).max() for F in ser) * x0 ** k for k in range(len(ser[0]))])

out = []
for label, rel in STATES:
    S = L.load(f"{RAW}/{rel}")
    x0 = S["nodes"][0]
    stored = L.node(S, 0)
    rec = dict(label=label, path=rel, D=S["D"], M=S["M"], Delta=S["Delta"], kc_hp=S["meta"]["kc"], x0=x0,
               min_c0=float(S["c0"].min()), max_p1=float(np.abs(S["p1"]).max()))
    sums = {}
    for K in KS:
        t0 = time.time()
        with np.errstate(all="ignore"):
            st, ser = L.series_state(S, K)
        sums[K] = st
        rec[f"layout_K{K}"] = [float(np.abs(a - b).max()) for a, b in zip(st, stored)]
        if K == KS[-1]:
            T = terms(ser, x0)
            rec["T_k"] = {int(k): float(T[k]) for k in (1, 2, 4, 8, 12, 16, 20, 24, 28, 32, 36, 40)}
            rec["T_ratio_k32_to_40"] = float(T[40] / T[32]) if T[32] > 0 else None
            rec["T_ratio_k24_to_32"] = float(T[32] / T[24]) if T[24] > 0 else None
            rec["T_ratio_k16_to_24"] = float(T[24] / T[16]) if T[16] > 0 else None
    # tail q (K -> K+8) over fields, absolute at x0
    rec["q_16_24"] = float(max(np.abs(a - b).max() for a, b in zip(sums[16], sums[24])))
    rec["q_24_32"] = float(max(np.abs(a - b).max() for a, b in zip(sums[24], sums[32])))
    rec["q_32_40"] = float(max(np.abs(a - b).max() for a, b in zip(sums[32], sums[40])))
    # control: Delta x 1.001 must break the layout check
    with np.errstate(all="ignore"):
        stm, _ = L.series_state(S, 24, mutate_omega=1.0 / 1.001)
    rec["layout_K24_mut_omega"] = [float(np.abs(a - b).max()) for a, b in zip(stm, stored)]
    out.append(rec)
    print(f"{label:18s} D {S['D']:.5f} minc0 {rec['min_c0']:.4e}  layout(K24) " + " ".join(f"{v:.1e}" for v in rec["layout_K24"]) +
          f" | q16-24 {rec['q_16_24']:.1e} q24-32 {rec['q_24_32']:.1e} q32-40 {rec['q_32_40']:.1e} | T40/T32 {rec['T_ratio_k32_to_40']:.2e}"
          f" | mutΔ " + " ".join(f"{v:.1e}" for v in rec["layout_K24_mut_omega"]), flush=True)
json.dump(out, open(sys.argv[1], "w"), indent=1)
