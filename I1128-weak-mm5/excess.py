"""(local power of sigma_min(S)/E - predicted) x sqrt(n1 n2), n = D - 2, from compare.log"""
import math, re
pred = {}
for line in open("compare.log"):
    m = re.match(r"M = (\d): local power of sigma_min / E, predicted ([\d.]+)", line)
    if m:
        M, p = m[1], float(m[2])
    m = re.match(r"\s+D ([\d.]+) -> ([\d.]+): J ([\d.]+), S ([\d.]+);", line)
    if m:
        a, b, S = float(m[1]), float(m[2]), float(m[4])
        print(f"M {M} D {a:g} -> {b:g}: S {S:.3f}, excess x n {(S - p) * math.sqrt((a - 2) * (b - 2)):.0f}")
