"""The center series of an rtshoot state past the light cone: python3 tail.py STATE [--J=100] [--u=0.03] [--bits=400]"""
import math, struct, sys, time
from flint import arb, arb_mat, ctx

def read(path):
    L = open(path).read().split('\n'); h = {}
    for i, l in enumerate(L):
        w = l.split(); h[w[0]] = w[1:]
        if w[0] == 'n': break
    z = []
    for l in L[i + 1:]:
        if l.strip():
            s = arb(0)
            for x in l.split(): s += arb(struct.unpack('>d', bytes.fromhex(x))[0])
            z.append(s.mid())
    D = arb(float(h['D'][0])) + arb(float(h['D'][1]))
    return D, int(h['M'][0]), z

def dmat(M, odd):
    pi = arb.pi(); ks = [arb(2 * k + 1) / 2 for k in range(-M // 2, M // 2)] if odd else [arb(k) for k in range(-M // 2 + 1, M // 2)]
    g = {m: (-sum((k * (2 * pi * m * k / M).sin() for k in ks), arb(0)) / M).mid() for m in range(1 - M, M)}
    return arb_mat([[g[j - l] for l in range(M)] for j in range(M)])

class Center:
    def __init__(s, D, M):
        s.D, s.M, s.de, s.do = D, M, dmat(M, 0), dmat(M, 1)
    def dt(s, f, odd):
        r = (s.do if odd else s.de) * arb_mat([[x] for x in f]); return [r[i, 0].mid() for i in range(s.M)]
    def series(s, d2, d3, d4, mu, n):
        """order 2q+1 of w, s2, s3, s4 and 2q of d2, d3, d4 at each t, as [field][q][t]; orders up to n in xi"""
        D, M = s.D, s.M; n2, n3 = D - 2, D - 3; R = range(M); imu = (1 / mu).mid()
        # per t: lists over q, for dot products
        W, S2, S3, S4, E, V = ([[] for _ in R] for _ in range(6)); D2, D3, D4 = [[x] for x in d2], [[x] for x in d3], [[x] for x in d4]
        def dot(a, b, k):  # sum_{i=0..k} a_i b_{k-i}
            return s_dot(a, b, k)
        gd2, gd3, gd4 = list(d2), list(d3), list(d4)
        for k in range(1, n + 1, 2):
            q = (k - 1) // 2
            t2, t3, t4 = s.dt(gd2, 0), s.dt(gd3, 0), s.dt(gd4, 1)
            w1, s21, s31, s41 = [], [], [], []
            for i in R:
                if q:
                    we, ss, uu, wv, su = dot(W[i], E[i], q-1), dot(S2[i], S2[i], q-1), dot(S4[i], S4[i], q-1), dot(W[i], V[i], q-1), dot(S4[i], S2[i], q-1)
                else: we = ss = uu = wv = su = arb(0)
                dd, vv, d23, d42 = dot(D2[i], D2[i], q), dot(D4[i], D4[i], q), dot(D2[i], D3[i], q), dot(D4[i], D2[i], q)
                a = (we + dd) * n3
                r1 = 2 * (a + 2 * (wv + d23) - (uu + vv)); r2 = we * n3 - ss + dd * n2; r3 = -(a + uu - vv) / 2; r4 = su - d42
                w = -(r1 * imu) / (k + n2) / 8
                x2 = ((k * gd2[i] + t2[i] * imu - r2 * imu / 2) - 2 * w * n3) / (k + 2)
                x3 = ((k * gd3[i] + t3[i] * imu - r3 * imu * n2 / 2) + w * n3 * n2) / k
                x4 = (k * gd4[i] + t4[i] * imu + r4 * imu * n2 / 2) / (k + n2)
                w, x2, x3, x4 = w.mid(), x2.mid(), x3.mid(), x4.mid()
                W[i].append(w); S2[i].append(x2); S3[i].append(x3); S4[i].append(x4); E[i].append((w - 2 * x2).mid()); V[i].append((x3 - x2).mid())
                s21.append(x2); s31.append(x3); s41.append(x4)
            t2, t3, t4 = s.dt(s21, 0), s.dt(s31, 0), s.dt(s41, 1)
            gd2 = [(x + t * imu / (k + 1)).mid() for x, t in zip(s21, t2)]; gd3 = [(x + t * imu / (k + 1)).mid() for x, t in zip(s31, t3)]; gd4 = [(x + t * imu / (k + 1)).mid() for x, t in zip(s41, t4)]
            for i in R: D2[i].append(gd2[i]); D3[i].append(gd3[i]); D4[i].append(gd4[i])
        return dict(w=W, s2=S2, s3=S3, s4=S4, d2=D2, d3=D3, d4=D4)

def s_dot(a, b, k):
    r = arb(0)
    for i in range(k + 1): r += a[i] * b[k - i]
    return r.mid()

def harm(M, odd):
    """rows cos, sin of each harmonic over M"""
    pi = arb.pi(); out = []
    for h in ([k + .5 for k in range(M // 2)] if odd else list(range(M // 2))):
        out.append((h, [(2 * (arb(h) * 2 * pi * j / M).cos() / M).mid() for j in range(M)], [(2 * (arb(h) * 2 * pi * j / M).sin() / M).mid() for j in range(M)]))
    return out

def amp(H, f):
    o = {}
    for h, c, s in H:
        a = sum((x * y for x, y in zip(c, f)), arb(0)); b = sum((x * y for x, y in zip(s, f)), arb(0)); o[h] = float((a * a + b * b).sqrt().mid())
    return o

if __name__ == '__main__':
    o = dict(a[2:].split('=') for a in sys.argv[2:]); J = int(o.get('J', 100)); u = float(o.get('u', .03)); ctx.prec = int(o.get('bits', 400))
    D, M, z = read(sys.argv[1]); mu = z[-1]; C = Center(D, M); H = harm(M, 1); uh = 1.2 / (float(D) - 2); r = arb(u / uh)
    print('D', float(D), 'M', M, 'u cone %.5f' % uh, 'xi at u %.3f' % math.sqrt(u / uh))
    show = [.5, 1.5, 2.5, 3.5, 4.5, 5.5, 7.5, 10.5, 15.5]; js = [q for q in range(0, J + 1, max(1, J // 10))]
    for name, m in [('solved', None)] + [(f'harmonic {m} + 1e-3', m) for m in (1.5, 2.5, 3.5)]:
        d4 = z[2 * M:3 * M]; t0 = time.time()
        if m is not None: d4 = [(x + arb(10) ** -3 * (m * 2 * arb.pi() * j / M).cos()).mid() for j, x in enumerate(d4)]
        S = C.series(z[:M], z[M:2 * M], d4, mu, 2 * J)
        print(name, '%.1f s' % (time.time() - t0)); print('   j ' + ''.join(f'{h:>9}' for h in show))
        for q in js:
            if q < len(S['d4'][0]):
                a = amp(H, [(S['d4'][i][q] * r ** q).mid() for i in range(M)]); print('%4d ' % q + ''.join('%9.1e' % a[h] for h in show), flush=True)
