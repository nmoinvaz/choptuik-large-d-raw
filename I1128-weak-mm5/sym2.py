import numpy as np, sys
sys.path.insert(0, '/Users/nathan/Source/choptuik-1128s/solver/factored_s')
import join2_weak as w
p = w.zero(3)
G, _ = w.generator(p, 3)
ev, V = np.linalg.eig(G)
K = np.linalg.solve(w.fast_matrix(p, 3, w.XI1), w.jump_jacobian(p, 3, w.XI1)) @ w.column_map(p, 3)
P = np.eye(4)[::-1]
pair = [int(np.argmin(abs(ev - e.conjugate()))) for e in ev]
print("pairs", pair, "ev", ev)
print("ev residual", [f"{abs(ev[pair[i]] - ev[i].conjugate()):.1e}" for i in range(4)])
print("V residual", [f"{np.abs(V[:, pair[i]] - P @ V[:, i].conj()).max():.1e}" for i in range(4)])
A = np.linalg.solve(V, K)
print("A row residual (rel)", [f"{np.abs(A[pair[i]] + A[i].conj()).max() / np.abs(A[i]).max():.1e}" for i in range(4)])
print("K column residual (rel)", [f"{np.abs(K[:, j] + P @ K[:, j].conj()).max() / np.abs(K[:, j]).max():.1e}" for j in range(4)])
print("K column norms", [f"{np.abs(K[:, j]).max():.1e}" for j in range(4)])
