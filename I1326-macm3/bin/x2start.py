"""x2 starts at M = 7 from its M = 5 row of zeros.csv: F7 = 0, and F7 = F5 (F5/F3) with F_nu = B_nu + i C_nu.
usage: x2start.py zeros.csv out.json [--mutate=conj]   (also prints the same predictor at the known first zero against
its stored M = 7 harmonics; exit 1 if that is off by more than 2% of |F7|; --mutate=conj must fail)"""
import csv
import json
import sys

mut = "--mutate=conj" in sys.argv
F = lambda B, C: complex(float(B), float(C))
pred = lambda z3, z5: z5 * (z5.conjugate() / z3 if mut else z5 / z3)
r = next(r for r in csv.DictReader(open(sys.argv[1])) if r["zero"] == "x2" and r["M"] == "5")
base = [r[k] for k in ("A", "wf", "B3", "C3", "B5", "C5")]
z7 = pred(F(r["B3"], r["C3"]), F(r["B5"], r["C5"]))
# certify_M.START[7]: the known first zero at M = 7
k = [2.719236758, 1.000025616, 0.1489781885, 0.01477082589, 0.008424258841, 0.001511206903,
     0.00047421005233162084, 0.00012168208161603022]
e = abs(pred(F(k[2], k[3]), F(k[4], k[5])) - F(k[6], k[7])) / abs(F(k[6], k[7]))
out = {"F7zero": base + ["0", "0"], "F7geo": base + [f"{z7.real:.12f}", f"{z7.imag:.12f}"],
       "known_zero_predictor_rel_error": e}
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(json.dumps(out))
sys.exit(0 if e <= 0.02 else 1)
