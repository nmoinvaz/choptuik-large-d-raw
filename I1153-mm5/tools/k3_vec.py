"""Compare my weak vectors with dh610's at 3.0115r (n x 8 unit columns, same unknown layout: centre 2M, K node blocks of 4M, horizon 2M, Delta).
Usage: k3_vec.py MINE_X.npz DH610_weak.npz OUT.json [--mutate]. --mutate reverses my vector's unknowns in the centre block; every cosine must collapse."""
import sys, json, numpy as np
a = np.load(sys.argv[1]); b = np.load(sys.argv[2]); mut = "--mutate" in sys.argv
X, Y = np.array(a["X"], float), np.array(b["X"], float)
assert X.shape == Y.shape, (X.shape, Y.shape)
if mut: X[:640] = X[:640][::-1]
nx = np.linalg.norm(X, axis=0); ny = np.linalg.norm(Y, axis=0)
C = (X / nx).T @ (Y / ny)
M = (X.shape[0] - 1) // 88  # n = 2M + 4M K + 2M + 1 with K 21
out = dict(norm_mine=nx.tolist(), norm_dh610=ny.tolist(), abs_cos=np.abs(C).tolist(), delta_mine=(X[-1] / nx).tolist(), delta_dh610=(Y[-1] / ny).tolist(),
           sigma_mine=a["sigma_exact"].tolist() if "sigma_exact" in a.files else None, sigma_dh610=b["sigma"].tolist())
# the weakest vector's centre profile: top unknowns by |x|
def top(v, n=6): i = np.argsort(-abs(v))[:n]; return [(int(k), float(v[k] / np.linalg.norm(v))) for k in i]
out["top_mine_0"] = top(X[:, 0]); out["top_dh610_0"] = top(Y[:, 0])
json.dump(out, open(sys.argv[3], "w"), indent=1)
print("|cos| (rows mine 0..7, cols dh610 0..7), max per row:"); np.set_printoptions(precision=4, suppress=True, linewidth=160); print(abs(C))
print("delta (unit) mine", np.round(np.array(out["delta_mine"]), 8), "\n      dh610", np.round(np.array(out["delta_dh610"]), 8))
print("top mine v0", out["top_mine_0"], "\ntop dh610 v0", out["top_dh610_0"])
if mut: sys.exit(0 if abs(C[0, 0]) < 0.1 else 1)
