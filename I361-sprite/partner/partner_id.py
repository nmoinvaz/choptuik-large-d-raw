# exact check of 10.9.3: random rational P_k, no code shared with route3_partner.py
import random
from fractions import Fraction as F
random.seed(1); N = 41
P = {k: F(random.randint(-9, 9) or 1, random.randint(1, 9)) for k in range(2, N, 2)}
E = {0: F(1)}
for k in range(2, N, 2):
    E[k] = -sum(m * P[m] * E[k - m] for m in range(2, k + 1, 2)) / k
def run(near=1):
    q = {1: F(3, 7)}; bad = 0
    for nu in range(3, N + 1, 2):
        q[nu] = -sum(E[nu - m] * q[m] for m in range(1, nu, 2))
        for kap in (1, 3, -2):
            c = sum(q[m] * (-near * (nu - m) * P[nu - m] + (kap - nu) * E[nu - m]) for m in range(1, nu, 2))
            bad += c != (1 - kap) * q[nu]
    return bad
print("nu = 3 to", N, "kappa = 1, 3, -2: mismatches", run(), "; with the near end times 3/2:", run(F(3, 2)))
