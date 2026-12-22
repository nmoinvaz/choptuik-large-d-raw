"""block_check.py: Z1 of 13.8.1 on random block matrices with a known answer. B = [[B11, B12], [-C, I - N]] stands for DH (tail in the second row), Ah = B11^-1.
diag: A = [[Ah, 0], [0, I]], the note's text; low: A = [[Ah, 0], [C Ah, I]]. kappa = |Ah B12|, lam = |N|, max norms."""
import numpy as np
rng = np.random.default_rng(3); inf = lambda A: np.abs(A).sum(1).max(); bad = [0, 0, 0]; ex = None
for t in range(2000):
    n, m = 6, 9; B11 = rng.normal(size=(n, n)); B12 = rng.normal(size=(n, m)); C = rng.normal(size=(m, n)); N = rng.normal(size=(m, m))
    Ah = np.linalg.inv(B11); B12 *= 10 ** rng.uniform(-4, -1) / inf(Ah @ B12); C *= 10 ** rng.uniform(-1, 1.5) / inf(C); N *= rng.uniform(.3, .95) / inf(N)
    B = np.block([[B11, B12], [-C, np.eye(m) - N]]); I = np.eye(n + m); k, l, c = inf(Ah @ B12), inf(N), inf(C)
    Ad = np.block([[Ah, np.zeros((n, m))], [np.zeros((m, n)), np.eye(m)]]); Al = np.block([[Ah, np.zeros((n, m))], [C @ Ah, np.eye(m)]])
    zd, zl = inf(I - Ad @ B), inf(I - Al @ B); note = l + k * (1 + c / (1 - l)); mine = max(k, l + c * k)
    bad[0] += zd > note * (1 + 1e-9); bad[1] += zl > mine * (1 + 1e-9); bad[2] += zl > note * (1 + 1e-9)
    if ex is None and zd > 1 > note: ex = (zd, note, zl, mine)
print("of 2000: the note's Z1 is below the true one for A = Ah + I in %d, for A with the block C Ah in %d; max(kappa, lam + |C| kappa) fails in %d" % (bad[0], bad[2], bad[1])); print("example: true Z1 %.3f with A = Ah + I, the note's bound %.3f; with the block %.3f, bound %.3f" % ex)
for name, l, k in (("h 320", .9301, 1.211e-3), ("c 620", .9563, 2.843e-3), ("h 400", .663, 1.3e-5), ("c 720", .8235, 1.7e-4)): print(name, "Z1 < 1 needs |C| <", "%.3g" % ((1 - l) / k))
