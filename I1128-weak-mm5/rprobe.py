"""R(n) = V n^G V^-1 (n S / E) Cmap^-1 against Dg = DJ and against Dk = M^-1 DJ, M = 3 and 5"""
import numpy as np, sys
sys.path.insert(0, '/Users/nathan/Source/choptuik-1128s/solver/factored_s')
import join2_weak as w
for M in (3, 5):
    p = w.zero(M)
    G, _ = w.generator(p, M)
    ev, V = np.linalg.eig(G)
    C = w.column_map(p, M)
    dJ = w.jump_jacobian(p, M, w.XI1)
    targets = dict(Dg=dJ, Dk=w.stokes(p, M, w.XI1))
    prev = None
    for n, Y, d in w.load_blocks('s', M, 'theorem'):
        n = float(n)
        Yf = np.array([[float(Y[i, j]) for j in range(Y.cols)] for i in range(Y.rows)])
        R = ((V * n ** ev) @ np.linalg.solve(V, Yf)).real @ np.linalg.inv(C)
        out = [f"M={M} D {d['D']}: |R| {np.linalg.norm(R):.3e}"]
        for name, T in targets.items():
            c = np.vdot(T, R).real / np.vdot(T, T).real
            out.append(f"{name}: c {c:.3e}, |R - c T|/|R| {np.linalg.norm(R - c * T) / np.linalg.norm(R):.3f}")
        if prev is not None:
            out.append(f"direction change from the point before {np.linalg.norm(R / np.linalg.norm(R) - prev / np.linalg.norm(prev)):.3f}")
        prev = R
        print("; ".join(out), flush=True)
