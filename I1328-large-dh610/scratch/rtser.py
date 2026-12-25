"""RT's equations as one system for all powers of u = xi^2 at once, d2, d3, d4 at order J + 1 set to zero (the method of #361 in RT's
variables, float64): python3 rtser.py STATE STEPS [--D=] [--rho=] [--out=X.npz] [--jac=1]     STEPS = H:J:rho:D,...
Unknowns: harmonics 0..H-1 of d2, d3, 0.5..H-0.5 of d4 at each order times rho^q, and 1/mu. STATE an rtshoot state or X.npz"""
import sys, time, math, numpy as np

class Ser:
    def __init__(s, D, H, J, rho, mutate=''):
        s.D, s.H, s.J, s.rho, s.mutate = D, H, J, rho, mutate
        s.Mp = Mp = 3 * H + 1; t = 2 * np.pi * np.arange(Mp) / Mp
        s.fr = [np.array([0.] + [k for k in range(1, H) for _ in 'cs']), np.array([k + .5 for k in range(H) for _ in 'cs'])]
        s.B, s.P, s.d = [], [], []
        for o in (0, 1):
            f = s.fr[o]; n = len(f); B = np.zeros((Mp, n)); dv = np.zeros((n, n)); st = 1 - o
            if not o: B[:, 0] = 1
            for i in range(st, n, 2):
                B[:, i], B[:, i + 1] = np.cos(f[i] * t), np.sin(f[i] * t); dv[i + 1, i], dv[i, i + 1] = -f[i], f[i]
            s.B.append(B); s.P.append(np.where(f == 0, 1, 2)[:, None] * B.T / Mp); s.d.append(dv)
        # projection onto the harmonics kept of a product of two such fields: exact on 3H + 1 points (a product of two odd ones is even in t's sign)
        s.n0, s.n1 = 2 * H - 1, 2 * H; s.m = 2 * s.n0 + s.n1; s.n = s.m * (J + 1) + 1
        s.sl = [slice(0, s.n0), slice(s.n0, 2 * s.n0), slice(2 * s.n0, s.m)]
    def res(s, x, jac=True, tail=False):
        D, J, rho, m, n, Mp = s.D, s.J, s.rho, s.m, s.n, s.Mp; n2, n3 = D - 2, D - 3; tau = x[-1]; X = x[:-1].reshape(J + 1, m)
        val = lambda: np.zeros((J + 1, Mp)); tan = lambda: np.zeros((Mp, J + 1, n)) if jac else None
        F = {k: val() for k in ('D2', 'D3', 'D4', 'W', 'S2', 'S4', 'E', 'V')}; T = {k: tan() for k in F}; R = np.zeros((J + 1, m)); Jm = np.zeros((J + 1, m, n)) if jac else None
        for i, (k, o) in enumerate((('D2', 0), ('D3', 0), ('D4', 1))):
            F[k][:] = X[:, s.sl[i]] @ s.B[o].T
            if jac:
                for q in range(J + 1): T[k][:, q, q * m + np.arange(m)[s.sl[i]]] = s.B[o]
        def dot(a, b, k, f):
            """sum over i of a_i b_(k-i), times f"""
            A, Bb = F[a][:k + 1], F[b][k::-1] if k >= 0 else 0; c = ((k + 1) * m)
            v = f * np.einsum('it,it->t', A, Bb)
            if not jac: return v, None
            d = np.zeros((Mp, n)); Ar = f * A[::-1].T.copy()[:, None]
            sm = lambda w, G: (np.matmul(w, G[:, :k + 1, :c])[:, 0], np.matmul(w, G[:, :k + 1, -1:])[:, 0, 0]); d[:, :c], d[:, -1] = sm(Ar, T[b])
            if a == b: d *= 2
            else: e = sm(f * F[b][k::-1].T.copy()[:, None], T[a]); d[:, :c] += e[0]; d[:, -1] += e[1]
            return v, d
        lin = lambda *p: (sum(c * a[0] for c, a in p), sum(c * a[1] for c, a in p) if jac else None)
        zero = (np.zeros(Mp), np.zeros((Mp, n)) if jac else None)
        def times(a):       # a times 1/mu
            if not jac: return tau * a[0], None
            d = tau * a[1]; d[:, -1] += a[0]; return tau * a[0], d
        cut = lambda a, o: (s.P[o] @ a[0], s.P[o] @ a[1] if jac else None)
        back = lambda a, o: (s.B[o] @ a[0], s.B[o] @ a[1] if jac else None)
        for q in range(J + 1):
            k = 2 * q + 1
            g = lambda f, i, o: ((X[q, s.sl[i]]), None if not jac else np.eye(m, n, q * m)[s.sl[i]])
            d2, d3, d4 = g('D2', 0, 0), g('D3', 1, 0), g('D4', 2, 1)
            we, ss, uu, wv, su = [dot(a, b, q - 1, rho) for a, b in (('W', 'E'), ('S2', 'S2'), ('S4', 'S4'), ('W', 'V'), ('S4', 'S2'))] if q else [zero] * 5
            dd, vv, d23, d42 = [dot(a, b, q, 1.) for a, b in (('D2', 'D2'), ('D4', 'D4'), ('D2', 'D3'), ('D4', 'D2'))]
            r1 = lin((2 * n3, we), (2 * n3, dd), (4, wv), (4, d23), (-2, uu), (-2, vv)); r2 = lin((n3, we), (-1, ss), (n2, dd))
            r3 = lin((-n3 / 2, we), (-n3 / 2, dd), (-.5, uu), (.5, vv)); r4 = lin((1, su), (-1, d42))
            if s.mutate == 'coef': r3 = lin((1.001, r3))
            r1, r2, r3, r4 = [times(cut(r, o)) for r, o in ((r1, 0), (r2, 0), (r3, 0), (r4, 1))]
            t = [times((s.d[o] @ v[0], s.d[o] @ v[1] if jac else None)) for v, o in ((d2, 0), (d3, 0), (d4, 1))]
            w = lin((-1 / (8 * (k + n2)), r1))
            s2 = lin((k / (k + 2), d2), (1 / (k + 2), t[0]), (-.5 / (k + 2), r2), (-2 * n3 / (k + 2), w))
            s3 = lin((1, d3), (1 / k, t[1]), (-n2 / 2 / k, r3), (n3 * n2 / k, w))
            s4 = lin((k / (k + n2), d4), (1 / (k + n2), t[2]), (n2 / 2 / (k + n2), r4))
            for nm, a, o in (('W', w, 0), ('S2', s2, 0), ('S4', s4, 1), ('E', lin((1, w), (-2, s2)), 0), ('V', lin((1, s3), (-1, s2)), 0)):
                b = back(a, o); F[nm][q] = b[0]
                if jac: T[nm][:, q] = b[1]
            for i, (a, o) in enumerate(((s2, 0), (s3, 0), (s4, 1))):
                b = times((s.d[o] @ a[0], s.d[o] @ a[1] if jac else None)); c = lin((rho, a), (rho / (k + 1), b)); sc = 1 / (1 + rho * (s.fr[o] * tau) ** 2 / (k * (k + 1)))
                R[q, s.sl[i]] = -c[0] * sc
                if q < J: R[q, s.sl[i]] += X[q + 1, s.sl[i]] * sc
                if jac:
                    Jm[q, s.sl[i]] = -c[1] * sc[:, None]
                    if q < J: Jm[q, np.arange(m)[s.sl[i]], (q + 1) * m + np.arange(m)[s.sl[i]]] += sc
        a, b = 2 * s.n0, 2 * s.n0 + 1; c0, s0 = s.ph; r = np.append(R.ravel(), x[a] * s0 - x[b] * c0)
        if not jac: return r, None
        A = np.zeros((n, n)); A[:-1] = Jm.reshape(-1, n); A[-1, a], A[-1, b] = s0, -c0
        return r, A
    def Delta(s, x): return 4 * np.pi / x[-1] + 2 * np.pi * x[s.n0]
    def newton(s, x, it=12, tol=1e-15, say=True):
        s.ph = x[2 * s.n0], x[2 * s.n0 + 1]; tr = []
        r, A = s.res(x)
        for i in range(it):
            y = np.linalg.solve(A, -r); lam = 1.
            while True:
                xn = x + lam * y; rn, _ = s.res(xn, False); 
                if np.abs(rn).max() < (1 - .2 * lam) * np.abs(r).max() or np.abs(y).max() < 1e-9 or lam < 1e-3: break
                lam /= 2
            tr.append(f'{np.abs(y).max():.1e}*{lam:g}'); x = xn; done = np.abs(y).max() < 1e-12 or lam < 1e-3
            if done: r = rn; break
            r, A = s.res(x)
        s.tr = tr; s.r = np.abs(r).max(); s.A = A; return x

def grid(s, x, o):
    """x of the grid s on that of o"""
    y = np.zeros(o.n); X, Y = x[:-1].reshape(s.J + 1, s.m), y[:-1].reshape(o.J + 1, o.m); y[-1] = x[-1]
    for q in range(min(s.J, o.J) + 1):
        for a, b in zip(s.sl, o.sl):
            k = min(a.stop - a.start, b.stop - b.start); Y[q, b.start:b.start + k] = X[q, a.start:a.start + k] * (o.rho / s.rho) ** q
    return y

if __name__ == '__main__':
    o = dict(a[2:].split('=', 1) for a in sys.argv[3:]); steps = [(int(a), int(b), float(c), float(d)) for a, b, c, d in (z.split(':') for z in sys.argv[2].split(','))]
    if sys.argv[1].endswith('.npz'):
        z = np.load(sys.argv[1]); old = Ser(float(z['D']), int(z['H']), int(z['J']), float(z['rho'])); x = z['x']
    else:
        import tail; tail.ctx.prec = 300; D, M, z = tail.read(sys.argv[1]); H = steps[0][0]; J0 = int(o.get('J0', 4)); C = tail.Center(D, M)
        S = C.series(z[:M], z[M:2 * M], z[2 * M:3 * M], z[-1], 2 * J0); old = Ser(float(D), min(H, M // 2), J0, 1.); G = Ser(float(D), min(H, M // 2), J0, 1.); x = np.zeros(old.n); th = 2 * np.pi * np.arange(M) / M
        for i, (k, od) in enumerate((('d2', 0), ('d3', 0), ('d4', 1))):
            B = np.array([[(np.sin if (j % 2) != (od == 0 and 1 or 0) and f else np.cos)(f * a) if f else 1. for j, f in enumerate(old.fr[od])] for a in th]) if 0 else np.column_stack([np.ones(M) if f == 0 else (np.cos if (j % 2 == (0 if od else 1)) else np.sin)(f * th) for j, f in enumerate(old.fr[od])])
            P = np.where(old.fr[od] == 0, 1, 2)[:, None] * B.T / M
            for q in range(J0 + 1): x[q * old.m + np.arange(old.m)[old.sl[i]]] = P @ np.array([float(S[k][j][q]) for j in range(M)])
        x[-1] = 1 / float(z[-1]); print('start Delta %.15f' % old.Delta(x))
    if o.get('jac'):
        s = Ser(steps[0][3], *steps[0][:3]); y = grid(old, x, s); s.ph = y[2 * s.n0], y[2 * s.n0 + 1]; y = y + 1e-3 * np.random.default_rng(1).normal(size=s.n) * (np.abs(y).max() * 1e-2); r, A = s.res(y); v = np.random.default_rng(2).normal(size=s.n); e = 1e-6
        print('jacobian vs differences %.1e' % (np.abs((s.res(y + e * v, False)[0] - s.res(y - e * v, False)[0]) / 2 / e - A @ v).max() / np.abs(A @ v).max()))
    for H, J, rho, D in steps:
        t0 = time.time(); s = Ser(D, H, J, rho, o.get('mutate', '')); x = s.newton(grid(old, x, s)); old = s; X = np.abs(x[:-1].reshape(J + 1, s.m))
        print(f'D {D:g} H {H} J {J} rho {rho:g} n {s.n}: |r| {s.r:.1e} Delta {s.Delta(x):.16f} steps {" ".join(s.tr)}; last order {X[-1].max():.1e}, orders ' + ' '.join('%.0e' % X[q].max() for q in range(0, J + 1, max(1, J // 6))) + '; d4(0) ' + ' '.join('%.1e' % math.hypot(*x[2 * s.n0 + 2 * h:2 * s.n0 + 2 * h + 2]) for h in range(H)) + f' {time.time() - t0:.0f} s', flush=True)
        if o.get('sv'): S = np.linalg.svd(s.A / np.linalg.norm(s.A, axis=0), compute_uv=False); print('singular values, columns scaled', S[0], S[-4:])
        if 'out' in o: np.savez(o['out'], x=x, D=D, H=H, J=J, rho=rho)
