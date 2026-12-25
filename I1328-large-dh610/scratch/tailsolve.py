"""Newton on the center data alone, with "order J of d2, d3, d4 is zero" in place of the light cone:
python3 tailsolve.py STATE [--J=30] [--H=8] [--Mp=32] [--bits=500] [--iter=8] [--move=h:size] [--out=F] [--D=] [--sv=1]
Unknowns: harmonics 0..H-1 of d2, d3 and 0.5..H-0.5 of d4, and mu; products on Mp points, each order cut to the harmonics kept."""
import sys, time, math, json
from tail import *
from mpmath import mp, mpf

class Gal(Center):
    def __init__(s, D, M, H):
        s.D, s.M, s.H = D, M, H; pi = arb.pi(); s.n = 2 * H - 1, 2 * H
        th = [2 * pi * j / M for j in range(M)]
        ev = [[arb(1)] * M] + [f for k in range(1, H) for f in ([(k * t).cos() for t in th], [(k * t).sin() for t in th])]
        od = [f for k in range(H) for f in ([(arb(2 * k + 1) / 2 * t).cos() for t in th], [(arb(2 * k + 1) / 2 * t).sin() for t in th])]
        s.B = [arb_mat(ev), arb_mat(od)]                                     # rows: basis functions at the points
        s.P = [arb_mat([[x * (1 if (i == 0 and o == 0) else 2) / M for x in r] for i, r in enumerate(b)]) for o, b in enumerate((ev, od))]
        dv = []
        for o in (0, 1):
            f = arb(o) / 2; n = s.n[o]; R = [[arb(0)] * M for _ in range(n)]
            fr = ([(0, None)] if o == 0 else []) + [(k, c) for k in range(1 - o, H) for c in 'cs']
            src = (ev, od)[o]
            for i, (k, c) in enumerate(fr):
                if c is None: continue
                kk = arb(k) + f; other = src[i + 1] if c == 'c' else src[i - 1]
                R[i] = [-kk * x if c == 'c' else kk * x for x in other]
            dv.append(arb_mat(R))
        # d/dt then on the points, from the points (cutting to the harmonics kept)
        s.Q = [(s.B[o].transpose() * s.P[o]) for o in (0, 1)]; s.T = [(dv[o].transpose() * s.P[o]) for o in (0, 1)]
        s.Q = [mid(q) for q in s.Q]; s.T = [mid(q) for q in s.T]
    def mul(s, A, f): r = A * arb_mat([[x] for x in f]); return [r[i, 0].mid() for i in range(r.nrows())]
    def dt(s, f, odd): return s.mul(s.T[odd], f)
    def run(s, y, J):
        """harmonics of (d2, d3, d4) at each order 0..J in u"""
        ne, no = s.n; mu = y[-1]
        pts = [s.mul(s.B[o].transpose(), y[a:b]) for o, a, b in ((0, 0, ne), (0, ne, 2 * ne), (1, 2 * ne, 2 * ne + no))]
        S = s.series(*pts, mu, 2 * J); s.S = S
        return S
    def rows(s, S, q, fields=('d2', 'd3', 'd4')):
        out = []
        for f in fields:
            o = 1 if f[1] == '4' else 0; out += s.mul(s.P[o], [S[f][i][q] for i in range(s.M)])
        return out

def mid(A): return arb_mat([[A[i, j].mid() for j in range(A.ncols())] for i in range(A.nrows())])

if __name__ == '__main__':
    o = dict(a[2:].split('=', 1) for a in sys.argv[2:]); J = int(o.get('J', 30)); H = int(o.get('H', 8)); Mp = int(o.get('Mp', 32)); ctx.prec = int(o.get('bits', 500))
    D, M, z = read(sys.argv[1]); mu = z[-1]
    if 'D' in o: D = arb(o['D'])
    G0 = Gal(D, M, H); G = Gal(D, Mp, H); ne, no = G.n
    y = [x for a, od in ((0, 0), (1, 0), (2, 1)) for x in G0.mul(G0.P[od], z[a * M:(a + 1) * M])] + [mu]
    # the time origin: the state's own ratio in harmonic 0.5 of d4 is kept
    c0, s0 = y[2 * ne], y[2 * ne + 1]
    if 'move' in o:
        h, e = o['move'].split(':'); y[2 * ne + 2 * int(float(h) - .5)] += arb(e)
    if 'mu' in o: y[-1] += arb(o['mu'])
    n = len(y); eps = arb(2) ** -(ctx.prec // 3); ref = o.get('ref')
    for J in [int(x) for x in o['Js'].split(',')] if 'Js' in o else [J]:
        def F(y): return G.rows(G.run(y, J), J) + [(y[2 * ne] * s0 - y[2 * ne + 1] * c0).mid()]
        t0 = time.time(); steps = []; f = F(y)
        for it in range(int(o.get('iter', 8))):
            A = [[None] * n for _ in range(n)]; f0 = max(abs(float(x)) for x in f)
            for j in range(n):
                y2 = list(y); y2[j] = (y2[j] + eps).mid(); g = F(y2)
                for i in range(n): A[i][j] = ((g[i] - f[i]) / eps).mid()
            dy = arb_mat(A).solve(arb_mat([[-x] for x in f])); step = max(abs(float(dy[i, 0].mid())) for i in range(n)); lam = 1.
            while True:
                y1 = [(y[i] + dy[i, 0] * lam).mid() for i in range(n)]; f1 = F(y1); s1 = arb_mat(A).solve(arb_mat([[-x] for x in f1]))
                nx = max(abs(float(s1[i, 0].mid())) for i in range(n))
                if nx <= (1 - lam / 4) * step or lam < 1e-3: break
                lam /= 2
            y, f = y1, f1; steps.append('%.0e' % step + ('' if lam == 1 else '*%g' % lam))
            if nx < 1e-35 or lam < 1e-3: break
        d = y[-1] * 4 * arb.pi()
        print(f'J {J} H {H} steps {" ".join(steps)} -> {nx:.0e}; Delta {d.mid().str(28, radius=False)}' + (f' - ref {float((d - arb(ref)).mid()):.2e}' if ref else '') + f' {time.time() - t0:.0f} s', flush=True)
        if lam < 1e-3: break
    if 'out' in o: json.dump([x.str(60, radius=False) for x in y], open(o['out'], 'w'))
    H4 = [float((y[2 * ne + 2 * k] ** 2 + y[2 * ne + 2 * k + 1] ** 2).sqrt().mid()) for k in range(H)]; print('d4 harmonics', ' '.join('%.1e' % h for h in H4))
    r = arb(.03 * (float(D) - 2) / 1.2); S = G.run(y, J + 4)
    print('tail d4 max x (0.03/u)^j:', ' '.join('%d:%.0e' % (q, max(abs(float((x * r ** q).mid())) for x in G.rows(S, q, ('d4',)))) for q in range(0, J + 5, 4)))
