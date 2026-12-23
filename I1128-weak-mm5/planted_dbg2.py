import numpy as np, sys
sys.path.insert(0, '/Users/nathan/Source/choptuik-1128s/solver/factored_s')
import join2_weak as w
for M in (3, 5):
    p = w.zero(M)
    G, _ = w.generator(p, M)
    ev, V = np.linalg.eig(G)
    K = np.linalg.solve(w.fast_matrix(p, M, w.XI1), w.jump_jacobian(p, M, w.XI1)) @ w.column_map(p, M)
    P = np.eye(len(ev))[::-1]
    print(M, "K + P conj K", float(np.abs(K + P @ K.conj()).max() / np.abs(K).max()), flush=True)
    data = w.load_blocks('/Users/nathan/Source/out-1128s/s', M, "theorem")
    try:
        w.planted(data, ev, V, K)
        print(M, "planted built")
    except AssertionError as e:
        print(M, "failed:", e)
