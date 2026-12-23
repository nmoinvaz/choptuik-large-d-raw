"""x2's stored M = 3 and M = 5 records (hp/i1080/zeros.csv): the M 3 to 5 shift and |F5/F3|.
F = A sin t + sum B_nu sin nu t + C_nu cos nu t, so |F_nu| = |(B_nu, C_nu)|.
usage: stored_x2.py zeros.csv out.csv [--mutate=m5]   (exit 0 iff the shift equals the 0.0815 of F241 to 5e-5;
--mutate=m5 reads the M = 5 row of x1 instead and must fail)"""
import csv
import sys
from math import hypot

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mut = "--mutate=m5" in sys.argv
rows = list(csv.DictReader(open(args[0])))
m3 = next(r for r in rows if r["zero"] == "x2" and r["M"] == "3")
m5 = next(r for r in rows if r["zero"] == ("x1" if mut else "x2") and r["M"] == "5")
dA = float(m5["A"]) - float(m3["A"])
dw = float(m5["wf"]) - float(m3["wf"])
shift = hypot(dA, dw)
F1 = float(m5["A"])
F3 = hypot(float(m5["B3"]), float(m5["C3"]))
F5 = hypot(float(m5["B5"]), float(m5["C5"]))
F33 = hypot(float(m3["B3"]), float(m3["C3"]))
out = {"A_M3": m3["A"], "w_M3": m3["wf"], "A_M5": m5["A"], "w_M5": m5["wf"], "dA_35": f"{dA:.6f}",
       "dw_35": f"{dw:.6f}", "shift_35": f"{shift:.6f}", "F3_over_F1_M3": f"{F33 / float(m3['A']):.6f}",
       "F3_over_F1_M5": f"{F3 / F1:.6f}", "F5_over_F3_M5": f"{F5 / F3:.6f}"}
with open(args[1], "w") as fh:
    w = csv.DictWriter(fh, list(out), lineterminator="\n")
    w.writeheader()
    w.writerow(out)
for k, v in out.items():
    print(k, v)
ok = abs(shift - 0.0815) <= 5e-5
print("shift against F241's 0.0815:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
