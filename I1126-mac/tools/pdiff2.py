"""#1126, t5's questions on D 1e5's p rows: which rows of hp's kfreeze-3 horizon block are the join, and the join
mismatch by theta harmonic in D 1e5's guess, gated start and patched state, and in D 1e4's converged held state.

hp (model.rs Ctx::freeze) makes the horizon block's p rows P_low(mismatch) + P_high p1, P_low onto the odd harmonics
k <= kfreeze; form_s.py's HeldS subtracts the held field h (p1's harmonics 5-13) from those rows. So for kfreeze 3 a raw
hp residual's p rows are the mismatch at k = 1, 3 and p1's own harmonics at k >= 5.

    python3 pdiff2.py SCRATCH   (from solver/factored_s)
"""
import sys
import numpy as np
import mpmath as mp
sys.path.insert(0, '.')
from join_s import load_z, series_at

mp.mp.dps = 60
S = sys.argv[1]


def harm(v):
    M = len(v)
    th = [i * mp.pi / M for i in range(M)]
    return {k: mp.fsum(v[i] * mp.expj(-k * th[i]) for i in range(M)) / M for k in range(1, M, 2)}


def mismatch(z, mt, coef):
    M, K = int(mt['M']), len(mt['nodes'])
    xl = mp.mpf(float(mt['nodes'][-1]))
    c = np.load(coef, allow_pickle=True)
    tl = (1 - xl * xl) / (1 + mp.mpf(float(c['a'])) * xl * xl)
    p, m, cc = series_at(c, tl, xl)
    on = 2 * M + 3 * M * (K - 1)
    return [x - y for x, y in zip(p + m + cc, z[on:on + 3 * M])]


def fmt(d, ks):
    return " ".join("%d:%.1e" % (k, abs(d[k])) for k in ks)


mt, zph = load_z(S + '/states/D100000_ph.npz')
_, zj = load_z(S + '/states/I1098-win2_ladder_D100000_jump_jump_ks100600.npz')
mtg, zg = load_z(S + '/chk/D100000_guess.npz')
M = int(mt['M'])
print("D 1e5: guess ks %s kc %s; gated start ks %s kc %s; patched kfreeze %s" % (mtg['ks'], mtg['kc'], mt['ks'], mt['kc'],
                                                                                 mt['kfreeze']))
print("  entries: guess vs gated start differ in %d of %d (max %.2e); patched vs gated start in %d (all in p1: %s)" % (
    sum(1 for a, b in zip(zg, zj) if a != b), len(zj), float(max(abs(a - b) for a, b in zip(zg, zj))),
    sum(1 for a, b in zip(zph, zj) if a != b), all(i < M for i, (a, b) in enumerate(zip(zph, zj)) if a != b)))
F = mismatch(zph, mt, S + '/raw1126/I1126-mac/band0/D100000_a1_coef.npz')
r = np.load(S + '/states/I1124-dh370_base_base8_ks100600.npz')
parts = [r['arr_%d' % q] for q in range(len(r.files))]
K = len(mt['nodes'])
Fu = [mp.fsum(mp.mpf(float(q[i])) for q in parts) for i in range(3 * M * K, 3 * M * (K + 1))]
hF, hU, h1 = harm(F[:M]), harm(Fu[:M]), harm(zph[:M])
ks = list(range(1, M, 2))
print("  join mismatch p (A_0, a 1, K 230) |c_k|: " + fmt(hF, ks))
print("  p1 of the patched state       |c_k|: " + fmt(h1, ks))
print("  base8 p rows                  |c_k|: " + fmt(hU, ks))
print("  base8 minus the kfreeze-3 rows (mismatch at k <= 3, p1 at k >= 5), |c_k|: " +
      fmt({k: hU[k] - (hF[k] if k <= 3 else h1[k]) for k in ks}, ks))
print("  base8 minus mismatch at every k: " + fmt({k: hU[k] - hF[k] for k in ks}, ks))
for nm, q in (("m", 1), ("c", 2)):
    d = [Fu[q * M + i] - F[q * M + i] for i in range(M)]
    print("  %s rows: max |base8 - A_0 mismatch| %.2e, max |mismatch| %.2e" % (nm, float(max(abs(x) for x in d)),
                                                                            float(max(abs(x) for x in F[q * M:(q + 1) * M]))))
m4, z4 = load_z(S + '/states/I1088-mac-a_form_s_ks_scan_D10000_converged_step.npz')
F4 = mismatch(z4, m4, S + '/raw1126/I1126-mac/band0/D10000_a1_coef.npz')
M4 = int(m4['M'])
h4, h41 = harm(F4[:M4]), harm(z4[:M4])
print("D 1e4 converged held state (kfreeze %s, held %s, ks %s, recorded max |F| 6.434e-25):" % (m4['kfreeze'], m4.get('held'), m4['ks']))
print("  join mismatch p |c_k|: " + fmt(h4, list(range(1, M4, 2))))
print("  p1 |c_k|:              " + fmt(h41, list(range(1, M4, 2))))
for nm, q in (("p", 0), ("m", 1), ("c", 2)):
    print("  %s rows: max |mismatch| %.2e" % (nm, float(max(abs(x) for x in F4[q * M4:(q + 1) * M4]))))
