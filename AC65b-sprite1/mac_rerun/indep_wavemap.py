"""Independent check of the wave-map l = 0 spectrum of f0 = 2 arctan(rho/sqrt(d-2)) and of its 1/d series.
Own derivation from u_tt = u_rr + (d-1)/r u_r - (d-1) sin(2u)/(2 r^2), rho = r/(T-t), s = -ln(T-t), u = f + e^(lam s) v:
  (1 - rho^2) v'' + ((d-1)/rho - 2(lam+1) rho) v' - lam(lam+1) v - (d-1) cos(2 f0)/rho^2 v = 0,
multiplied by rho^2 (1 + rho^2/a^2)^2, a^2 = d - 2, so that every coefficient is a polynomial. Own Frobenius series at
rho = 0 (exponent 1) and rho = 1 (exponent 0, the solution analytic at the light cone), Wronskian at rho = 1/2.
Compares with the eps-form series of the hierarchy CSV (sum k <= 40) and with the sprite's Frobenius roots.
usage: indep_wavemap.py HIER.csv SPEC_B.json [--mutate=coef]"""
import sys, csv, json
import mpmath as mp
mp.mp.dps = 50
mut = '--mutate=coef' in sys.argv
def pmul(a, b):
    c = [mp.mpf(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c
def padd(*ps):
    n = max(len(p) for p in ps); c = [mp.mpf(0)] * n
    for p in ps:
        for i, x in enumerate(p): c[i] += x
    return c
def pscale(p, s): return [s * x for x in p]
def shift(p, x0):   # p(x + x0) as coefficients in x
    out = [mp.mpf(0)]
    for c in reversed(p):
        out = padd(pmul(out, [x0, mp.mpf(1)]), [c])
    return out
def coeffs(d, lam):
    a2 = mp.mpf(d) - 2; d1 = mp.mpf(d) - 1
    if mut: d1 = d1 * mp.mpf('1.01')
    g = [mp.mpf(1), 0, 1 / a2]              # 1 + rho^2/a^2
    g2 = pmul(g, g)
    h = [mp.mpf(1), 0, -1 / a2]             # 1 - rho^2/a^2
    P = pmul([0, 0, 1, 0, -1], g2)           # rho^2 (1 - rho^2) g^2
    Q = pmul([0, d1, 0, -2 * (lam + 1)], g2) # rho ((d-1) - 2(lam+1) rho^2) g^2
    R = padd(pscale(pmul([0, 0, 1], g2), -lam * (lam + 1)), pscale(padd(pscale(pmul(h, h), 2), pscale(g2, -1)), -d1))
    return P, Q, R
def series(P, Q, R, s, N):
    """Frobenius series sum a_n x^(n+s), a_0 = 1, of P v'' + Q v' + R v = 0 in Euler form (P = O(x^2), Q = O(x))."""
    p = lambda j: P[j] if j < len(P) else 0
    q = lambda j: Q[j] if j < len(Q) else 0
    r = lambda j: R[j] if j < len(R) else 0
    I = lambda t, j: p(j + 2) * t * (t - 1) + q(j + 1) * t + r(j)
    a = [mp.mpf(1)]
    for n in range(1, N):
        acc = mp.mpf(0)
        for j in range(1, n + 1):
            acc += I(n - j + s, j) * a[n - j]
        a.append(-acc / I(n + s, 0))
    return a
def val(a, s, x):
    v = sum(c * x ** (n + s) for n, c in enumerate(a))
    dv = sum(c * (n + s) * x ** (n + s - 1) for n, c in enumerate(a))
    return v, dv
def W(d, lam, N=220):
    P, Q, R = coeffs(d, lam)
    a0 = series(P, Q, R, 1, N)
    # at rho = 1: x = rho - 1; multiply by x so the point is in Euler form
    P1, Q1, R1 = [pmul([0, 1], shift(c, 1)) for c in (P, Q, R)]
    a1 = series(P1, Q1, R1, 0, N)
    v0, dv0 = val(a0, 1, mp.mpf('0.5'))
    v1, dv1 = val(a1, 0, mp.mpf('-0.5'))
    return v0 * dv1 - dv0 * v1
hier = {}
for r in csv.DictReader(open(sys.argv[1])):
    if r['form'] == 'eps' and r['branch'].isdigit():
        hier.setdefault(int(r['branch']), {})[int(r['k'])] = mp.mpf(r['lambda_k'])
spec = json.load(open(sys.argv[2]))
ok = True
print(f"{'d':>4} {'branch':>6} {'own root':>26} {'|own - series|':>15} {'|own - sprite|':>15}")
for d in (4, 20, 100):
    for b in (1, 2):
        ser = sum(c / mp.mpf(d) ** k for k, c in hier[b].items())
        try:
            lam = mp.findroot(lambda L: W(d, L), ser, tol=mp.mpf(10) ** -40)
        except Exception as e:
            print(f"{d:>4} {b:>6}  no root: {e}"); ok = False; continue
        rec = [x for x in spec if float(x['d']) == d]
        sp = None
        if rec:
            roots = [mp.mpf(z if isinstance(z, str) else z[0] if isinstance(z, list) else z.get('lam', z.get('root'))) for z in rec[0]['roots']]
            sp = sorted([z for z in roots if z < 0], reverse=True)[b - 1]
        ds = abs(lam - ser); dsp = abs(lam - sp) if sp is not None else mp.nan
        print(f"{d:>4} {b:>6} {mp.nstr(lam, 22):>26} {mp.nstr(ds, 3):>15} {mp.nstr(dsp, 3):>15}")
        bound = mp.mpf('1e-12') if d == 4 else mp.mpf('1e-25')
        if not ds < bound: ok = False
gauge = W(6, mp.mpf(1)) / W(6, mp.mpf('1.01'))
print("gauge: |W(1)/W(1.01)| at d = 6:", mp.nstr(abs(gauge), 3))
if not abs(gauge) < mp.mpf('1e-30'): ok = False
print("RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
