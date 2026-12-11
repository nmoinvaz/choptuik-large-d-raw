"""Share of each weak vector of X_A inside span(X_B), same M. Usage: weak_same.py A_X.npz B_X.npz [--mutate]
Control: a random unit vector's share (about 8/n); --mutate permutes B's rows and must give shares near 0 (exit 1 if not)."""
import sys, numpy as np
A = np.load(sys.argv[1])["X"]; B = np.load(sys.argv[2])["X"]
rng = np.random.default_rng(1)
if "--mutate" in sys.argv: B = B[rng.permutation(B.shape[0])]
G = A.T @ B; sh = (G ** 2).sum(1)
r = np.random.default_rng(0).normal(size=A.shape[0]); r /= np.linalg.norm(r)
print("share in span(B):", np.round(sh, 4), "random:", ((B.T @ r) ** 2).sum())
print("|diag overlap|:", np.round(np.abs(np.diag(G)), 4))
if "--mutate" in sys.argv: sys.exit(0 if sh.max() < 0.01 else 1)
