"""bar.md's checks: (a) the 22-node states at the table's D against the table's rows; (b) the walk's first state against
the quartic (and cubic) in ln e through the table's 15 rows on D <= 3.02. Exit 1 if any difference exceeds its bar."""
import csv, json, math, sys
import numpy as np
table, spec, proof = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, proof)
import la
SF, SB = 1.25e-5, 4.42e-5                       # bar.md: rms about the quartic, |F1| and beta/sqrt(e)
rows = list(csv.DictReader(open(table)))
tab = {float(r["D"]): r for r in rows}
low = [r for r in rows if float(r["D"]) <= 3.02 + 1e-12]
e = np.array([float(r["D"]) - 3 for r in low]); L = np.log(e)
yF = np.array([float(r["F1"]) for r in low]); yB = np.array([float(r["beta"]) for r in low]) / np.sqrt(e)
coef = {}
for deg in (3, 4):
    A = np.c_[[L ** j for j in range(deg + 1)]].T
    coef[deg] = (la.lstsq(A, yF, cov=False).x, la.lstsq(A, yB, cov=False).x)
ok = True
for line in open(spec):
    r = json.loads(line)
    D = r["D"]; ee = D - 3
    F1, bs = r["F1"], r["beta"] / math.sqrt(ee)
    if D in tab:
        t = tab[D]
        dF = F1 - float(t["F1"]); dB = bs - float(t["beta"]) / math.sqrt(ee)
        dD = r["Delta"] - float(t["Delta"])
        ratio = f"{dF / dD:+.1f}" if dD else "none, equal Delta"
        bF, bB, how = 3 * SF, 3 * SB, f"same D, table row (Delta diff {dD:+.3e}, |F1| diff / Delta diff {ratio})"
    else:
        v = {deg: [float(np.polyval(c[::-1], math.log(ee))) for c in coef[deg]] for deg in (3, 4)}
        dF, dB = F1 - v[4][0], bs - v[4][1]
        bF, bB = 3 * SF + abs(v[4][0] - v[3][0]), 3 * SB + abs(v[4][1] - v[3][1])
        how = f"quartic at D {D} (cubic gap |F1| {abs(v[4][0] - v[3][0]):.2e}, beta/sqrt(e) {abs(v[4][1] - v[3][1]):.2e})"
    gF, gB = abs(dF) <= bF, abs(dB) <= bB
    ok &= gF and gB
    print(f"{r['file']}: D {D} {how}\n   |F1| {F1:.10f} diff {dF:+.3e} bar {bF:.2e} {'OK' if gF else 'FAIL'};"
          f" beta/sqrt(e) {bs:.6f} diff {dB:+.3e} bar {bB:.2e} {'OK' if gB else 'FAIL'}")
print("all within the bar" if ok else "BAR FAILED")
sys.exit(0 if ok else 1)
