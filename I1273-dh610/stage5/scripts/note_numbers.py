"""The other numbers of notes/LOW_D.md section 21 (2026-12-22): python note_numbers.py CHECKOUT"""
import csv, math, os, sys
R = sys.argv[1]
sys.path.insert(0, os.path.join(R, "solver"))
import numpy as np
import lowD_endgame as E
P = os.path.join(R, "hp", "data", "f1_beta_resolved_lowD.csv")
e, F, beta = E.load(P)
rows = list(csv.DictReader(open(P)))
y = beta / np.sqrt(e)
for m in (0.05, 0.1, 0.2):
    k = e <= m
    x, r = E.lin(np.c_[np.ones(k.sum()), -np.log(e[k])], F[k])
    print(f"logarithm on D - 3 <= {m}: {x[1]:.2f} ln(1/(D-3)) {x[0]:+.2f}, rms {math.sqrt(np.mean(r**2)):.2f}, {k.sum()} rows, miss at the lowest D {F[0] - x[0] + x[1]*math.log(e[0]):+.2f}")
for a, b in ((0, 16), (16, 32), (32, 48), (48, 64)):
    print(f"-d|F1|/dln(D-3) between D {3+e[a]:.8f} and {3+e[b]:.8f}: {-(F[b]-F[a])/math.log(e[b]/e[a]):.2f}, local exponent {-math.log(F[b]/F[a])/math.log(e[b]/e[a]):.4f}, beta's {math.log(beta[b]/beta[a])/math.log(e[b]/e[a]):.4f}")
k29 = [i for i in range(len(e)) if 0.0279 < e[i] < 0.0301]
print("same at D 3.028-3.030:", -(F[k29[-1]]-F[k29[0]])/math.log(e[k29[-1]]/e[k29[0]]))
u = [i for i in range(len(rows)) if rows[i]["usable"] == "1"]
print(f"usable rows {len(u)}: y {min(y[u]):.5f} to {max(y[u]):.5f}; lowest D {rows[u[0]]['D']} y {y[u[0]]:.6f} |F1| {F[u[0]]:.3f} beta {beta[u[0]]:.6f}; at D 3.1 y {y[[i for i in u if abs(e[i]-0.1)<1e-9][0]]:.5f}")
m = list(csv.DictReader(open(os.path.join(R, "hp", "data", "beta_mcheck_lowD.csv"))))
for r in m:
    if float(r["D"]) < 3.0225:
        print(r["D"], r["case"], r["M"], r["M_ref"], r["dy"], r["dF1_rel"], r["dDelta"])
print("largest |dF1_rel|:", max((abs(float(r["dF1_rel"])), r["D"], r["case"], r["M"]) for r in m))
