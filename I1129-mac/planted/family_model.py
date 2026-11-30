"""#1129 measurement 3, the model written before the runs: band 1 in t = (1 - z)/(1 + a z) as
A_1 ~ b_0 (1 - t)^N + B(t), B(t_J) ~ b_0 with radius 1/a (z = infinity). At t_J = 1/(2 + a):
  C (cancellation, log10 of the largest term over the value) ~ max_j log10 C(N, j) t_J^j,
  the hump at the j of that maximum,
  K_0(1e-64) = max(the binomial part's last order above 1e-64, plus 1; B's (64 - log10((2+a)/2))/log10((2+a)/a)).
At a = 1, N 499 (measurement 2) the measured C is 59.5-61.0 with the largest term at j 124.
Usage: family_model.py [N ...]   (default 124 499 999 9999 49999 124999 499999)"""
import sys
from math import lgamma, log, log10, pi, sqrt

AS = (0, 0.25, 0.5, 1, 2, 4, 16)


def lc(n, k):
    return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) / log(10)


def model(N, a):
    t = 1 / (2 + a)
    lt = log10(t)
    best, jm, j0 = -1e300, 0, 0
    for j in range(N + 1):
        v = lc(N, j) + j * lt
        if v > best:
            best, jm = v, j
        if v > -64:
            j0 = j + 1
    jb = (64 - log10((2 + a) / 2)) / log10((2 + a) / a) if a > 0 else float("nan")
    return best, jm, j0, jb


Ns = [int(x) for x in sys.argv[1:]] or [124, 499, 999, 9999, 49999, 124999, 499999]
print("a: c_1 = log10((3+a)/(2+a)) per unit N; a with C <= 32 needs 2 + a >= N log10(e)/32 for large N")
for a in AS:
    print(f"  a {a}: c_1 {log10((3 + a) / (2 + a)):.4f}")
for N in Ns:
    print(f"N {N} (D {2 * N + 2}):")
    for a in AS:
        C, jm, j0, jb = model(N, a)
        k0 = max(j0, jb) if jb == jb else j0
        print(f"  a {a}: C {C:.1f}, hump j {jm}, binomial part to j {j0}, B part to j {jb:.0f}, K_0 {k0:.0f}, "
              f"usable (C <= 32): {'yes' if C <= 32 else 'no'}")
    amin = N * log10(2.718281828459045) / 32 - 2
    print(f"  smallest a with C <= 32 (large-N form): {amin:.1f}; its B part needs "
          f"{(64 - log10((2 + amin) / 2)) / log10((2 + amin) / amin) if amin > 0 else float('nan'):.0f} orders "
          f"({(64 - log10((2 + amin) / 2)) / log10((2 + amin) / amin) / N if amin > 0 else float('nan'):.2f} N)")
