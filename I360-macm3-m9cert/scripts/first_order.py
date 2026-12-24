"""first_order.py OUT: an ESTIMATE, not a check, of the M = 9 first- and zeroth-order terms at the end of the path,
from the M = 7 certificate and the M = 9 runs as far as they got.
first order, row i: M7 outer-column term(i) x (H9 / w9_i) / (h7 / w7_i) x r x (|Y l|9_i / |Y l|7_i'), r = V0(M9) /
V0(M7) at the same t (B9 takes B7 as its M = 7 row).  Assumes r at the end is as at the t shown.
q at the end: M7's end max|q| x q(M9) / q(M7) at the same t.
zeroth order, row i: M7 |Y g|_i / q_end x the M9 q_end / w9_i (B9 as B7, times its |Y l| ratio)."""
import json
import re
import sys

O = sys.argv[1]
text = open(O + "/logs/split.out").read().split("== split.py --mutate")[0]
outer = [float(v) for v in re.search(r"outer columns: (.*)", text).group(1).split()]
term7 = {3: outer[2], 5: outer[4], 7: outer[6], 9: outer[6]}
w7 = {3: 1e-29, 5: 1e-31, 7: 1e-32, 9: 1e-32}
w9 = {3: 1e-40, 5: 1e-43, 7: 1e-45, 9: 1e-46}
yl = {3: 1.0, 5: 1.0, 7: 1.0, 9: 6.9e-1 / 9.1}  # logs/margins.out


def history(name):
    rows = []
    for line in open(f"{O}/pilots/{name}.history"):
        m = re.match(r"leg 0 t (\S+) steps \d+ centre_q (\S+) state \S+ V0 (\S+)", line)
        if m:
            rows.append(tuple(map(float, m.groups())))
    return rows


def at(rows, t):
    return min(rows, key=lambda r: abs(r[0] - t))


row = re.search(r"\|Y g\| / width: +(.*)", open(O + "/logs/margins.out").read()).group(1).split()
yg7 = {3: float(row[2]) * w7[3], 5: float(row[4]) * w7[5], 7: float(row[6]) * w7[7]}
yg7[9] = yg7[7]
m7 = history("growth7")
q7end = 1.47e-34  # logs/margins.out, the stored main box
for name, label in (("growth28", "28/16"), ("growth32", "32/18"), ("growth36", "36/20")):
    rows = history(name)
    t = rows[-1][0]
    r = rows[-1][2] / at(m7, t)[2]
    qr = rows[-1][1] / at(m7, t)[1]
    print(f"{label}: at t = {t:.3f} (M7 row at t = {at(m7, t)[0]:.3f}) V0 ratio {r:.1e}, q ratio {qr:.1e}, "
          f"estimated end max|q| {q7end * qr:.1e}")
    print("   zeroth-order term |Y g| / width: "
          + "  ".join(f"B{k} {yg7[k] * yl[k] * qr / w9[k]:.1e}" for k in (3, 5, 7, 9)))
    for h in (1e-18, 1e-24):
        terms = {k: term7[k] * (h / w9[k]) / (1e-14 / w7[k]) * r * yl[k] for k in (3, 5, 7, 9)}
        print(f"   H = {h:.0e}: first-order term " + "  ".join(f"B{k} {v:.1e}" for k, v in terms.items())
              + f"; V0 ratio may still grow {1 / max(terms.values()):.1e}x before a row reaches 1")
