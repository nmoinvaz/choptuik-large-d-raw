#!/usr/bin/env python3
"""Forecast of Z at column (J+1, 1) and of Lemma 1's contraction q from the records of the last task, no new run.

Z ~ K (1 + (2J+1) e) / (2J+1), K fitted to stored records.  q ~ C d e_r, d = 1/(1 - e1 (2J+4)), e1 = e_r/(1 - e_r),
e_r = the interval's midpoint plus the disc radius, C fitted to out-361box3/diag/contraction_cut8.log."""
import json
import re

O = "/Users/nathan/Source/out-361box3/"


def shape(J, e): return (1 + (2 * J + 1) * e) / (2 * J + 1)


def d_of(J, er): return 1 / (1 - er / (1 - er) * (2 * J + 4))


def frac(s):
    a, b = s.split("/") if "/" in s else (s, "1")
    return int(a) / int(b)


print("K = Z_near / shape, from records")
K = []
for f in ["box_r2b/interval_16_of_17", "box_r3b/interval_0_of_4", "box_r3b/interval_3_of_4", "box_top_J60/interval_9_of_10"]:
    r = json.load(open(O + f + ".json"))
    b = frac(r["b"])
    K.append((r["J"], b, r["Z_near"] / shape(r["J"], b)))
    print(f"  {f}: J {r['J']} e {b:.6f} Z_near {r['Z_near']:.4f} K {K[-1][2]:.1f}")

C = []
for line in open(O + "diag/contraction_cut8.log"):
    m = re.match(r"J (\d+) rdisc (\S+) e up to (\S+): q = (\S+)  d = (\S+)", line)
    if m:
        J, rd, e, q, d = int(m[1]), frac(m[2]), float(m[3]), float(m[4]), float(m[5])
        # cut 8 of [21/6250, 1/250]: half width 4e-5
        C.append(q / (d * (e - 4e-5 + rd)))
print(f"C = q / (d e_r): {min(C):.1f} to {max(C):.1f} over {len(C)} lines")

print("\n| e | J | disc | d | q (fails above 0.92) | Z (61+, 1), K from J 72 | K from J 60 |")
print("|---|---|---|---|---|---|---|")
k72, k60 = K[2][2], K[3][2]
for e in (0.0036, 0.00368, 0.0038, 0.004, 0.0045, 1 / 198):
    for J in (60, 66, 72, 90):
        for rd in (1 / 2000, 1 / 4000, 1 / 8000):
            if J != 66 and rd != 1 / 2000: continue
            er = e - rd / 32 + rd
            x = er / (1 - er) * (2 * J + 4)
            q = f"{88 * d_of(J, er) * er:.2f}" if x < 1 else "disc too large"
            d = f"{d_of(J, er):.2f}" if x < 1 else "-"
            print(f"| {e:.6f} | {J} | 1/{round(1 / rd)} | {d} | {q} | {k72 * shape(J, e):.3f} | {k60 * shape(J, e):.3f} |")
