"""Row-by-row diagnosis of the D 1e5 horizon join: A_0 (band0/D100000_a1_coef.npz) against hp base8.
Run from solver/factored_s of wip/i1126-factored as: python3 pdiff.py DIR, where DIR/states holds D100000_ph.npz
(I1098-win2/ladder/D100000/jump/jump_ks100600_ph.npz), I1098-win2_ladder_D100000_jump_jump_ks100600.npz and
I1124-dh370_base_base8_ks100600.npz, and DIR/raw1126/I1126-mac/band0 the coefficients."""
import sys, json, numpy as np, mpmath as mp
sys.path.insert(0, '.')
from join_s import load_z, series_at
mp.mp.dps = 90
S = sys.argv[1]
mt, z = load_z(S + '/states/D100000_ph.npz')
mt2, z2 = load_z(S + '/states/I1098-win2_ladder_D100000_jump_jump_ks100600.npz')
M, K = int(mt['M']), len(mt['nodes'])
print('meta keys', sorted(mt.keys()))
for k in ('held', 'hold', 'kfreeze', 'freeze', 'h', 'ks', 'a', 'harmonics'):
    if k in mt: print(k, mt[k])
d = [abs(x - y) for x, y in zip(z, z2)]
idx = [i for i, v in enumerate(d) if v > 0]
print('entries differing _ph vs jump:', len(idx), idx[:40])
xl = mp.mpf(float(mt['nodes'][-1])); zl = xl * xl
c = np.load(S + '/raw1126/I1126-mac/band0/D100000_a1_coef.npz', allow_pickle=True)
tl = (1 - zl) / (1 + mp.mpf(float(c['a'])) * zl)
p, m, cc = series_at(c, tl, xl)
on = 2 * M + 3 * M * (K - 1)
node = z[on:on + 3 * M]
Ff = [x - y for x, y in zip(p + m + cc, node)]
r = np.load(S + '/states/I1124-dh370_base_base8_ks100600.npz')
parts = [r['arr_%d' % q] for q in range(len(r.files))]
Fu = [mp.fsum(mp.mpf(float(q[i])) for q in parts) for i in range(3 * M * K, 3 * M * (K + 1))]
for i in range(M):
    print('p[%2d] fact %10.3e unf %10.3e   m[%2d] fact %10.3e unf %10.3e  diff_m %9.2e' % (
        i, float(Ff[i]), float(Fu[i]), i, float(Ff[M + i]), float(Fu[M + i]), float(abs(Ff[M + i] - Fu[M + i]))))
dp = np.array([float(Fu[i] - Ff[i]) for i in range(M)])
th = np.arange(M) * np.pi / M
for lab, ph in (("odd k (antiperiodic)", np.exp(-1j * th)), ("even k (periodic)", np.ones(M))):
    F = np.fft.fft(dp * ph) / M
    k = [(2 * q + 1 if ph is not None and lab.startswith("odd") else 2 * q) for q in range(M)]
    top = np.argsort(-abs(F))[:5]
    print(lab, [(q, "%.2e" % abs(F[q])) for q in top])
def harm(v):
    F = np.fft.fft(np.asarray(v, float) * np.exp(-1j * th)) / M
    return {2 * q + 1: F[q] for q in range(M // 2)}, {-(2 * (M - q) - 1): F[q] for q in range(M // 2, M)}
p1 = [float(z[i]) for i in range(M)]
hd, hn = harm(dp)
h1, h1n = harm(p1)
print("k   dp_k                      p1_k                      ratio dp/p1")
for k in (1, 3, 5, 7, 9, 11, 13, 15):
    print("%2d  %-25s %-25s %s" % (k, "%.4e%+.4ej" % (hd[k].real, hd[k].imag), "%.4e%+.4ej" % (h1[k].real, h1[k].imag),
                                   "%.6g%+.3gj" % ((hd[k] / h1[k]).real, (hd[k] / h1[k]).imag) if abs(h1[k]) > 0 else "-"))
print("sqrt(n) =", float(mp.sqrt(mt["D"] - 2)))
i = max(range(3 * M), key=lambda j: abs(Ff[j]))
print("largest |F_fact| entry", i, mp.nstr(abs(Ff[i]), 20), "  base8 same entry", mp.nstr(abs(Fu[i]), 20))
print("max |F_fact|            ", mp.nstr(max(abs(x) for x in Ff), 20))
print("max over base8 m, c rows", mp.nstr(max(abs(x) for x in Fu[M:]), 20))
pk = [Fu[j] - Ff[j] for j in range(M)]
held = np.zeros(M)
F1 = np.fft.fft(np.asarray(p1, float) * np.exp(-1j * th))
G = np.zeros(M, complex)
for q in range(M):
    k = 2 * q + 1 if q < M // 2 else -(2 * (M - q) - 1)
    if abs(k) in (5, 7, 9, 11, 13):
        G[q] = F1[q]
held = (np.fft.ifft(G) * np.exp(1j * th)).real
rest = [float(pk[j]) - held[j] for j in range(M)]
print("p rows: |base8 - A0 - p1's harmonics 5-13| max %.3e" % max(abs(x) for x in rest))
dm = np.array([float(Fu[M + i] - Ff[M + i]) for i in range(M)])
dc = np.array([float(Fu[2 * M + i] - Ff[2 * M + i]) for i in range(M)])
hm, _ = harm(dm)
he = np.fft.fft(dc) / M
print("fast-mode prediction m/p = (1 - x_l)/(1 + x_l) = %.6f at c = 1" % ((1 - float(xl)) / (1 + float(xl))))
for k in (1, 3, 5, 7, 9):
    r = hm[k] / hd[k] if abs(hd[k]) > 0 else float("nan")
    print("k %2d  dp_k %.3e  dm_k %.3e  dm/dp %.6f%+.2ej" % (k, abs(hd[k]), abs(hm[k]), r.real, r.imag))
print("dc harmonics (even, periodic):", ["%d:%.2e" % (2 * q, abs(he[q])) for q in range(5)])
cl = np.array([float(z[on + 2 * M + i]) for i in range(M)])
xf = float(xl)
print("node c(theta) - 1: min %.4e max %.4e" % ((cl - 1).min(), (cl - 1).max()))
r = (cl - xf) / (cl + xf)
pp, _ = harm(dm / r)
for k in (1, 3):
    q = pp[k] / hd[k]
    print("k %d  p predicted from m with r(theta): %.4e  measured %.4e  ratio %.5f%+.4fj" % (k, abs(pp[k]), abs(hd[k]), q.real, q.imag))
Ffp = np.array([float(Ff[j]) for j in range(M)])
Gf = np.fft.fft(Ffp * np.exp(-1j * th))
Hf = np.zeros(M, complex)
for q in range(M):
    k = 2 * q + 1 if q < M // 2 else -(2 * (M - q) - 1)
    if abs(k) in (5, 7, 9, 11, 13):
        Hf[q] = Gf[q]
Ffh = (np.fft.ifft(Hf) * np.exp(1j * th)).real
rest = np.array(rest)
print("|F_fact p in harmonics 5-13| max %.3e" % abs(Ffh).max())
print("replace reading: |rest + F_fact p(5-13)| max %.3e" % abs(rest + Ffh).max())
print("add reading:     |rest|                  max %.3e" % abs(rest).max())
Fup = np.array([float(Fu[j]) for j in range(M)])
Gu = np.fft.fft((Fup - held) * np.exp(-1j * th))
print("base8 p minus p1(5-13), harmonics 5-13 left: max coef %.3e" % max(abs(Gu[q]) / M for q in range(M)
      if abs(2 * q + 1 if q < M // 2 else -(2 * (M - q) - 1)) in (5, 7, 9, 11, 13)))
print("base8 p minus p1(5-13): max %.3e   F_fact p outside 5-13 max %.3e" % (abs(Fup - held).max(), abs(Ffp - Ffh).max()))
print("|base8 p - p1(5-13) - F_fact p outside 5-13| max %.3e" % abs(Fup - held - (Ffp - Ffh)).max())
lo = rest + Ffh
hl, hln = harm(lo)
print("leftover harmonics:", " ".join("%d:%.1e" % (k, abs(hl[k])) for k in sorted(hl)))
print("p1 harmonics:      ", " ".join("%d:%.1e" % (k, abs(h1[k])) for k in sorted(h1)))
