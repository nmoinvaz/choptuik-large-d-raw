"""forecast26.py DIR: from poly.json and X.npy alone, what node 26 of 27 should show with the middle's center or inverse (J 90, M 41, K 9)"""
import json
import sys
import numpy as np

K, J, M = 9, 90, 41
o = json.load(open(f"{sys.argv[1]}/poly.json")); x = np.cos(np.pi * (2 * 26 + 1) / 54); T = np.polynomial.chebyshev.chebvander(x, K - 1)[0]
n = (J + 1) * (M + 1); d = np.zeros(n + 1, complex); out = 0.0
for m in range(1, K):                                      # xbar(e_26) - c_0; coefficient c_0 is the middle's center
    for v in o["Y"][m]:
        j, mu, z = int(v[0]), int(v[1]), complex(float(v[2]), float(v[3])) * T[m]
        if j <= J and abs(mu) <= M and mu % 2: d[j * (M + 1) + (mu + M) // 2] += z
        else: out += abs(z)
    d[n] += float(o["w"][m].split()[0].strip("[")) * T[m]
print(f"x {x:.5f}; |xbar(e_26) - c_0| in the block {np.abs(d[:n]).sum():.2e}, outside {out:.2e}, omega {abs(d[n]):.2e}")
X = np.load(f"{sys.argv[1]}/X.npy", mmap_mode="r"); Xe = np.array(sum(T[m] * X[m] for m in range(K))); X0 = np.array(X[0])
F = np.linalg.solve(Xe, d); col = np.abs(Xe).sum(0)
print(f"|F| = |X(e)^-1 delta| {np.abs(F[:n]).sum():.2e}; column-sum bound R = sum col |F| {(col[:n] * np.abs(F[:n])).sum():.2e}; plain |delta| {np.abs(d).sum():.2e}")
E = np.eye(n + 1) - np.linalg.solve(Xe.T, X0.T).T; c = np.abs(E).sum(0); k = int(c[:n].argmax())
E2 = np.eye(n + 1) - np.linalg.solve(X0.T, Xe.T).T; print(f"largest column of 1 - X(e) X_0^-1 (center, if A moves with the center alone): {np.abs(E2).sum(0)[:n].max():.2e}")
print(f"largest column of 1 - X_0 X(e)^-1: {c[:n].max():.2e} at j {k // (M + 1)}, mu {2 * (k % (M + 1)) - M}; omega's column {c[n]:.2e}; col(X_0)/col(X(e)) {np.abs(X0).sum(0).max() / col.max():.3f}")
