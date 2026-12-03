import sys, numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-373/solver/rt")
import gg_to_rt as G
prof = sys.argv[1]
g = G.GGMap(prof, verbose=True)
# rebuild A as in GGMap to inspect singular values
d = np.load(prof, allow_pickle=True)
p, m, a, c = d["p"], d["m"], d["a"], d["c"]
D, Delta = float(d["D"]), float(d["Delta"]); n = D - 2
M, Ng = p.shape[0], p.shape[1] - 1
T = Delta / 2
x, Dx = G.cheb01(Ng); X = x[None, :]
cx = np.zeros_like(c); cx[:, 1:] = (n - 1) * c[:, 1:] * (a[:, 1:] ** 2 - 1) / X[:, 1:]
lam = 1 - cx[:, -1].mean()
Dt = G.dtau_mat(M, T, False)
Lm = np.kron(Dt, np.eye(Ng + 1)) + (X - c).ravel()[:, None] * np.kron(np.eye(M), Dx) - lam * np.eye(M * (Ng + 1))
rows = np.kron(np.eye(M), Dx[-1][None, :])
A = np.vstack([Lm, rows])
s = np.linalg.svd(A, compute_uv=False)
print("A", A.shape, "smax", s[0], "cut", s[0] * np.finfo(float).eps * max(A.shape), "smallest 6", s[-6:])
print("# s below cut:", int((s < s[0] * np.finfo(float).eps * max(A.shape)).sum()))
print("res_wm", g.res_wm)
