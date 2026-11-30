"""#1119 step 4: does cut 1 (C horizon columns in flight) plus cut 2 (n = 4 tangents) fit D 100000 at 8 threads on win2?

    python3 compose.py [P0_GB [LIMIT_GB]]

A prediction, not a run. Model, per series order, ks 100600, T = 8 threads, qd (4-part) Jacobian:
  peak(C, n) = P0 - (T - C) x c x ks + C x e(n) x ks
P0     peak commit of today's run (every thread holds a horizon column), win2: 81.8 GB against a commit limit of 108.0 GB
       (t5, I1098-win2/ladder/D100000/mem.log: minimum headroom 26.2 GB; the run's own peak working set is 56.62 GB, build A)
c      memory of one horizon column in flight: 58.7 KiB/order (rings) or 41.1 (rings + window), step 3's 4-part fit
e(n)   extra of n tangents per evaluation in flight: 46.7 KiB/order for n = 4, 0 for n = 1 (macm3, this step)
C = T is today's kernel. Cut 2 alone is C = T with e; cut 1 alone is e = 0.
"""
import sys

ks, T = 100600, 8
P0 = float(sys.argv[1]) if len(sys.argv) > 1 else 81.8  # GB
LIM = float(sys.argv[2]) if len(sys.argv) > 2 else 108.0  # GB


def gb(kib_per_order):
    return kib_per_order * ks * 1024 / 1e9


print(f"win2 ks {ks}, T {T}: P0 {P0} GB, commit limit {LIM} GB, headroom {LIM - P0:.1f} GB (decimal GB)")
print(f"{'C':>2} | " + " | ".join(f"{b} n={n}" for b in ("rings", "window") for n in (1, 4)))
for C in range(1, T + 1):
    row = []
    for c in (58.7, 41.1):
        for e in (0.0, 46.7):
            p = P0 - (T - C) * gb(c) + C * gb(e)
            row.append(f"{p:6.1f} ({LIM - p:5.1f}){'*' if p <= LIM else ' '}")
    print(f"{C:>2} | " + " | ".join(row))
print("(headroom left, GB)  * fits under the commit limit")
