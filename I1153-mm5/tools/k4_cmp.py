"""Charts, plans and weak vectors of three D 3.0220 states (order k4): A = M 384 converged designed state, B = M 320 state,
C = B resampled exactly to M 384 (unconverged). Plan = meta nodes, segs, valley, design, kmax, match_node, kfreeze; chart = h, hp.
h, hp compared on the M 320 grid by the band-limited trig interpolation of C and A against B's FFT (all |q| <= 80).
python k4_cmp.py OUT.json [--mutate]   --mutate adds 1e-6 to one entry of A's h; the chart check must then fail (exit 1)."""
import json, sys, numpy as np
R = "."
def meta(f):
    a = np.load(f, allow_pickle=True); return a, json.loads(str(a["meta"]))
A, mA = meta("inputs/spectra/rn384_D3.0220_M384.npz")
B, mB = meta("inputs/spectra/mq_D3.0220_M320.npz")
C, mC = meta("states/seed_rn_D3.0220_M384.npz")
mut = "--mutate" in sys.argv
def hq(m, key, kmax=80):
    f = np.array(m[key], float)
    if mut and key == "h" and m is mA: f = f.copy(); f[3] += 1e-6
    g = np.fft.fft(f) / len(f); n = len(f)
    return {q: g[q % n] for q in range(-kmax, kmax + 1)}, f
out = {}
plan = ["nodes", "segs", "valley", "design", "kmax", "match_node", "kfreeze", "A", "kappa", "kc", "ks", "kt"]
for k in plan:
    out["plan_" + k] = {"A=C": mA.get(k) == mC.get(k), "B=C": mB.get(k) == mC.get(k), "A=B": mA.get(k) == mB.get(k)}
for key in ("h", "hp"):
    ha, fa = hq(mA, key); hb, fb = hq(mB, key); hc, fc = hq(mC, key)
    d = lambda x, y: max(abs(x[q] - y[q]) for q in x) / max(abs(v) for v in y.values())
    out["chart_" + key] = {"len A,B,C": [len(fa), len(fb), len(fc)], "rel|A-C|": d(ha, hc), "rel|B-C|": d(hb, hc), "rel|A-B|": d(ha, hb)}
# the unknowns: A and C share M 384; B is cut to the first 2M-point harmonics by the layout, so compare A with C only
za, zc = np.asarray(A["zh"], float), np.asarray(C["zh"], float)
out["z_A_vs_C"] = {"n": len(za), "max|A-C|": float(abs(za - zc).max()), "rel2": float(np.linalg.norm(za - zc) / np.linalg.norm(zc))}
out["Delta"] = {"A": float(mA["Delta"]), "B": float(mB["Delta"]), "C": float(mC["Delta"])}
for k in ("M", "D"): out[k] = {"A": mA[k], "B": mB[k], "C": mC[k]}
xa = np.load("out/weak/rn_conv_D3.0220_M384_X.npz"); xc = np.load("out/weak/rn_seed_D3.0220_M384_X.npz")
xa = xa[xa.files[0]]; xc = xc[xc.files[0]]
out["cos_A_C_weak"] = np.abs(xa.T @ xc)[:4, :4].tolist()
out["chart_same"] = bool(out["chart_h"]["rel|A-C|"] < 1e-12 and out["chart_hp"]["rel|A-C|"] < 1e-12)
json.dump(out, open(sys.argv[1], "w"), indent=1, default=str)
print(json.dumps({k: out[k] for k in ("chart_h", "chart_hp", "z_A_vs_C", "Delta", "chart_same")}, indent=1, default=str))
print({k: v for k, v in out.items() if k.startswith("plan_") and not all(v.values())})
print(np.round(out["cos_A_C_weak"], 6))
sys.exit(0 if out["chart_same"] else 1)
