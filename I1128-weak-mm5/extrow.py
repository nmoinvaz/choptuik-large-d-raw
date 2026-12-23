import numpy as np, sys
sys.path.insert(0, '/Users/nathan/Source/choptuik-1128s/solver/factored_s')
import join2_weak as w
mm = w.mpm()
p = w.zero(3); G, _ = w.generator(p, 3); ev, V = np.linalg.eig(G)
C = w.column_map(p, 3)
A1 = np.linalg.solve(V, w.stokes(p, 3, w.XI1) @ C); A2 = np.linalg.solve(V, w.stokes(p, 3, w.XI2) @ C)
j = int(min((i for i in range(4) if ev[i].imag > 0), key=lambda i: ev[i].imag))
p2 = w.SECOND[3]
B2 = np.linalg.solve(V, np.linalg.solve(w.fast_matrix(p, 3, w.XI1), w.jump_jacobian(p2, 3, w.XI1)) @ w.column_map(p2, 3))
print("slow row at xi1 0.2 against 0.18: sine %.2e; against the second zero's: %.3f" % (w.sine(A1[j], A2[j]), w.sine(A1[j], B2[j])))
data = [t for t in w.load_blocks('/Users/nathan/Source/out-1128s/s', 3, 'theorem') if t[2]['gap'] >= 10]
k0 = int(np.argmax(abs(A1[j])))
pts = []
for (n1, Y1, _), (n2, Y2, _) in zip(data, data[1:]):
    vals, R = mm.eig(mm.inverse(Y1) * Y2); L = mm.inverse(R)
    rows = [np.array([complex(L[k, i]) for i in range(4)]) for k in range(4)]
    v = min(rows, key=lambda r: w.sine(A1[j], r))
    pts.append((float(mm.sqrt(n1 * n2)), float(n1) + 2, float(n2) + 2, v / v[k0]))
target = A1[j] / A1[j][k0]
print("target row", np.round(target, 4))
for name, fs in [("1/n, 2 pairs", [lambda n: 1, lambda n: 1/n]), ("1/n, 1/n^2, 3 pairs", [lambda n: 1, lambda n: 1/n, lambda n: 1/n**2]),
                 ("1/n, ln n/n, 3 pairs", [lambda n: 1, lambda n: 1/n, lambda n: np.log(n)/n]),
                 ("1/n, ln n/n, 1/n^2, 4 pairs", [lambda n: 1, lambda n: 1/n, lambda n: np.log(n)/n, lambda n: 1/n**2])]:
    m = len(fs)
    for end in (len(pts) - 2, len(pts) - 1, len(pts)):
        use = pts[end - m:end]
        X = np.array([[f(n) for f in fs] for n, _, _, _ in use])
        v0 = np.linalg.solve(X, np.array([u[3] for u in use]))[0]
        print(f"{name}, D {use[0][1]:g} to {use[-1][2]:g}: sine {w.sine(target, v0):.2e}  max entry error {max(abs(v0 - target)):.2e}")
print("raw pairs:", " ".join(f"{u[1]:g}->{u[2]:g}:{w.sine(target, u[3]):.4f}" for u in pts))
