# formula_refit.py: the README's rational form (a0..a8 / 1 + b1 e + b2 e^2, e = 1/(D-2)) refitted on the dd rows, linearized (Delta (1 + b.e) = a.e), to see what the form allows
import sys, os, csv
sys.path.insert(0, 'D:/choptuik-i1178g/hp'); os.chdir('D:/choptuik-i1178g/hp')
import mpmath as mp
mp.mp.dps = 50
pts = {}
for r in csv.DictReader(open('data/delta_dd.csv')):
    if r['run'].startswith('lowD'): continue
    pts[mp.mpf(r['D'])] = mp.mpf(float(r['Delta_hi'])) + mp.mpf(float(r['Delta_lo']))
Ds = sorted(d for d in pts if d >= 4)
RA = ["1.6438975180", "4.0378045077e1", "2.5233285989e2", "2.0673502321e2", "-3.5709850575e2", "3.1347320996e2", "-4.1891374574e2", "3.2695252782e2", "-1.6050467699e2"]
RB = ["1.8251453626e1", "6.8182050167e1"]
def stored(D):
    e = 1 / (D - 2)
    return sum(mp.mpf(a) * e ** k for k, a in enumerate(RA)) / (1 + mp.mpf(RB[0]) * e + mp.mpf(RB[1]) * e ** 2)
def refit(lo, hi, na=9, nb=2, w=None):
    X = [d for d in Ds if lo <= d <= hi]
    A = mp.matrix(len(X), na + nb); y = mp.matrix(len(X), 1)
    for i, d in enumerate(X):
        e = 1 / (d - 2); v = pts[d]
        wi = 1 / (mp.mpf(1e-15) * 1) if w is None else w(d)
        for k in range(na): A[i, k] = wi * e ** k
        for k in range(1, nb + 1): A[i, na + k - 1] = -wi * v * e ** k
        y[i] = wi * v
    c = mp.lu_solve(A.T * A, A.T * y)
    a = [c[k] for k in range(na)]; b = [c[na + k] for k in range(nb)]
    def f(D):
        e = 1 / (D - 2)
        return sum(a[k] * e ** k for k in range(na)) / (1 + sum(b[k - 1] * e ** k for k in range(1, nb + 1)))
    return f
for name, f in (('stored formula (fitted 2026-10-19 on D 4-30.2)', stored), ('linearized refit on dd rows D 10-67.77', refit(10, 67.78)), ('linearized refit on dd rows D 10-30.2', refit(10, 30.2))):
    for lo, hi in ((10, 30.2), (30.2, 67.78)):
        X = [d for d in Ds if lo < d <= hi]
        m = max(abs(f(d) - pts[d]) for d in X)
        print(f"{name:52s} D {lo}-{hi}: max |formula - computed| {mp.nstr(m, 3)} over {len(X)} rows")
