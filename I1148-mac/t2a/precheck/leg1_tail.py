"""Leg 1's tail on real data (#1148, t5's check): the hp records' centre series (G0's dumps, 40 digits, terms trusted to
1e-30 between P and P + 512 bits) evaluated at |z| = r_c, as terms |a_j| r_c^j relative to the largest term.

    python3 leg1_tail.py COEF.json r_c [bar_digits ...]
For each field (u = p's odd powers in z, c = c's even powers): the term at j = 0, 25, 50, 75 and the last trusted j
(max over lanes, relative to the largest), the decay per j fitted over the last half (in log10), and the order K0 in x
at which the fitted tail reaches 10^-bar.
"""
import json
import sys

import mpmath as mp

mp.mp.dps = 50
d = json.load(open(sys.argv[1]))
rc = mp.mpf(sys.argv[2])
bars = [int(b) for b in sys.argv[3:]] or [30, 73]
print("%s, D %s, M %s, r_c %s" % (d["state"], d["D"], d["M"], sys.argv[2]))
for key in ("u", "c"):
    rows = d[key]
    terms = [max(abs(mp.mpf(v)) for v in row) * rc ** j for j, row in enumerate(rows)]
    top = max(terms)
    rel = [t / top for t in terms]
    J = len(rel)
    js = list(range(J // 2, J))
    ys = [mp.log10(rel[j]) for j in js]
    mj, my = sum(js) / len(js), sum(ys) / len(ys)
    slope = sum((j - mj) * (y - my) for j, y in zip(js, ys)) / sum((j - mj) ** 2 for j in js)
    icpt = my - slope * mj
    picks = [0, 25, 50, 75, J - 1]
    kk = ", ".join("j %d: %.1e" % (j, float(rel[j])) for j in picks if j < J)
    need = ", ".join("10^-%d at K0 %d" % (b, int(2 * ((-b - icpt) / slope)) + (1 if key == "u" else 0))
                     for b in bars)
    print("  %s: %s; last-half decay %.3f decades per j (ratio %.3f); fitted tail %s" % (
        key, kk, float(slope), float(10 ** slope), need))
