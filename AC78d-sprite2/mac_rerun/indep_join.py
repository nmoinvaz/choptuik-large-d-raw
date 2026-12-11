"""Independent check of ac78d's junction from its stored CSVs only (own fits through la.polyfit, own interpolation).
(a) k0 from sqrt(-eps) along leg 3; (b) zero of eps along the root-0 curve C0; (c) zeros of dy and d lnR0 between leg 3 and
C0; (d) the picture: if leg 3 deviates from C0 by order sqrt|eps|, then eps_C0(k) / sqrt(-eps_leg3(k)) is constant.
Control: --mutate=cross replaces leg 3's eps by a linear crossing, and (a)'s exponent test must fail."""
import sys, csv, math
import numpy as np
sys.path.insert(0, sys.argv[1])
import la
leg = list(csv.DictReader(open(sys.argv[2]))); c0 = list(csv.DictReader(open(sys.argv[3])))
mut = '--mutate=cross' in sys.argv
L = sorted([r for r in leg if float(r['k']) > 0.0805], key=lambda r: float(r['k']))
C = sorted(c0, key=lambda r: float(r['k']))
kl = np.array([float(r['k']) for r in L]); el = np.array([float(r['eps']) for r in L])
kc = np.array([float(r['k']) for r in C]); ec = np.array([float(r['eps']) for r in C])
yc = np.array([float(r['y']) for r in C]); Rc = np.log([float(r['R0']) for r in C])
if mut: el = -3e-3 * (0.0847683 - kl)        # a linear crossing instead of a touch
ok = True
# (a) exponent of -eps in (k0 - k) by a 3-parameter scan, and k0 from a line through sqrt(-eps), last 8 records
p = la.polyfit(kl[-8:], np.sqrt(-el[-8:]), 1); k0a = -p[1] / p[0]
x = np.log(k0a - kl[-12:]); yv = np.log(-el[-12:]); q = la.polyfit(x, yv, 1)
print(f"(a) k0 from sqrt(-eps), last 8: {k0a:.9f}; exponent of -eps in (k0 - k), last 12: {q[0]:.4f}")
if abs(q[0] - 2) > 0.02: ok = False; print("    exponent not 2: FAIL")
# (b) zero of eps on C0: quadratic through the 6 records nearest the sign change
i = np.argmin(np.abs(ec)); s = slice(max(i - 3, 0), i + 3)
pb = la.polyfit(kc[s] - 0.0848, ec[s], 2); r = np.roots(pb) + 0.0848
k0b = float(min(r.real, key=lambda t: abs(t - 0.0848)))
print(f"(b) zero of eps on C0: {k0b:.9f}")
# (c) C0 interpolated at leg 3's k by local cubics; dy and dlnR0 lines through the last 8
def interp(kq, ys):
    j = np.argsort(np.abs(kc - kq))[:6]; pc = la.polyfit(kc[j] - kq, ys[j], 3); return pc[-1]
yl = np.array([float(r['y']) for r in L]); Rl = np.log([float(r['R0']) for r in L])
inside = kl >= kc.min()
dy = np.array([yl[n] - interp(kl[n], yc) for n in range(len(kl)) if inside[n]])
dR = np.array([Rl[n] - interp(kl[n], Rc) for n in range(len(kl)) if inside[n]]); kin = kl[inside]
py = la.polyfit(kin[-8:], dy[-8:], 1); pR = la.polyfit(kin[-8:], dR[-8:], 1)
k0y, k0R = -py[1] / py[0], -pR[1] / pR[0]
print(f"(c) zero of dy: {k0y:.9f} (slope {-py[0]:.3f} per unit k0 - k); zero of d lnR0: {k0R:.9f} (slope {-pR[0]:.2f})")
spread = max(k0a, k0b, k0y, k0R) - min(k0a, k0b, k0y, k0R)
print(f"    spread of the four estimates: {spread:.2e}")
if spread > 1e-6: ok = False; print("    estimates disagree: FAIL")
# (d) eps_C0(k) / sqrt(-eps_leg3(k)) at leg 3's k
rat = np.array([interp(kl[n], ec) / math.sqrt(-el[n]) for n in range(len(kl)) if inside[n]])
print(f"(d) eps_C0 / sqrt(-eps_leg3) over {len(rat)} records: {rat.min():.5f} .. {rat.max():.5f} (relative spread {(rat.max()-rat.min())/abs(rat.mean()):.2e})")
if (rat.max() - rat.min()) / abs(rat.mean()) > 0.05: ok = False; print("    not constant: FAIL")
print("RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
