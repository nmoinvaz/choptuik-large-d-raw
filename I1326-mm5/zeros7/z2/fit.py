"""Predictor only: r1 = exp(k.d) (c + J d) fitted to the tuned points at radius 0.10 nearest the zero."""
import glob, json, os, sys
import numpy as np
os.chdir(os.path.expanduser("~/Source/out-1326y/z2/m7"))
P = []
for f in sorted(glob.glob("loc010/e*.json")) + sorted(glob.glob("g*.json")):
    d = json.load(open(f))
    if d.get("status") == "converged":
        P.append((f, float(d["A"]), float(d["w"]), complex(float(d["r1"][0]), float(d["r1"][1]))))
a0, w0 = 4.935, 1.267
def model(q, d):
    k1, k2 = q[0] + 1j * q[1], q[2] + 1j * q[3]
    c = q[4:6] + q[6:8] * d[0] + q[8:10] * d[1]
    return np.exp(k1 * d[0] + k2 * d[1]) * complex(c[0], c[1])
def solve(T, curved):
    D = [np.array([p[1] - a0, p[2] - w0]) for p in T]
    Z = [p[3] for p in T]
    s = min(abs(z) for z in Z[-3:])
    M = np.array([[1, d[0], d[1]] for d in D])
    cr, ci = (np.linalg.lstsq(M / np.array([abs(z) for z in Z])[:, None], np.array([v / abs(z) for v, z in zip(part, Z)]), rcond=None)[0]
              for part in ([z.real for z in Z], [z.imag for z in Z]))
    q = np.array([0, 0, 0, 0, cr[0] / s, ci[0] / s, cr[1] / s, ci[1] / s, cr[2] / s, ci[2] / s])
    free = range(10) if curved else range(4, 10)
    def res(q):
        r = [(model(q, d) * s - z) / abs(z) for d, z in zip(D, Z)]
        return np.array([x.real for x in r] + [x.imag for x in r])
    lam = 1e-3
    for _ in range(300):
        r = res(q)
        Jm = np.array([(res(q + 1e-7 * np.eye(10)[i]) - r) / 1e-7 for i in free]).T
        step = np.linalg.solve(Jm.T @ Jm + lam * np.eye(len(free)), -Jm.T @ r)
        qn = q.copy(); qn[list(free)] += step
        if np.linalg.norm(res(qn)) < np.linalg.norm(r):
            q, lam = qn, lam / 3
        else:
            lam *= 5
    x, y = q[6:8], q[8:10]
    d = -np.linalg.solve(np.array([x, y]).T, q[4:6])
    return a0 + d[0], w0 + d[1], np.abs(res(q)).max(), q[:4]
for name, T in (("all", P), ("near", [p for p in P if np.hypot(p[1] - a0, p[2] - w0) < 0.008]),
                ("near5", sorted(P, key=lambda p: np.hypot(p[1] - a0, p[2] - w0))[:6])):
    if len(T) >= 3:
        for curved in (False, True):
            if curved and len(T) < 6:
                continue
            A, w, e, k = solve(T, curved)
            print(f"{name} ({len(T)} pts) {'curved' if curved else 'affine'}: zero ({A:.7f}, {w:.7f}), worst misfit {e:.1e}, k {np.round(k, 1)}")
