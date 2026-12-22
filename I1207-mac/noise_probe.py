"""noise of the gamma rows by class, by fits of lambda in powers of 1/n (lambda_inf = 2 imposed), not by the cut form"""
import csv, json, sys
import mpmath as mp
mp.mp.dps = 80
S = sys.argv[1]
big = {}
for l in open(S):
    r = json.loads(l); big[mp.mpf(r["D"])] = mp.mpf(r["lam"])
def fit(pts, K):        # pts [(D, lam, sig)] -> coeffs of n^-1..n^-K, loo residuals
    A = mp.matrix(len(pts), K); b = mp.matrix(len(pts), 1)
    for i, (D, l, s) in enumerate(pts):
        n = D - 2
        for k in range(K): A[i, k] = n**(-(k+1)) / s
        b[i] = (l - 2) / s
    N = A.T * A; Ni = N**-1; c = Ni * (A.T * b)
    r = A * c - b
    loo = [r[i] / (1 - (A[i, :] * Ni * A[i, :].T)[0]) for i in range(len(pts))]
    return c, r, loo
pts = [(D, big[D], mp.mpf(1)) for D in sorted(big)]
print("large D alone, equal weights in lambda; LOO residuals")
for K in range(4, 11):
    c, r, loo = fit(pts, K)
    print(K, [mp.nstr(c[k], 14) for k in range(4)], "max|r|", mp.nstr(max(abs(x) for x in r), 2), "loo", [mp.nstr(x, 1) for x in loo])
print("joint 1/n fits: large D (sigma 1e-20 in lambda) and the dd rows from Dmin (sigma 1e-13): the dd rows' residuals")
dd = []
for r in csv.DictReader(open("hp/data/gamma_all.csv")):
    if r["kind"] == "dd": dd.append((mp.mpf(float(r["D"])), 1/mp.mpf(r["gamma"]), r["M"]))
for Dmin, Ks in ((24, (16, 18, 20)), (30, (13, 15, 17))):
    p = [(D, big[D], mp.mpf("1e-20")) for D in sorted(big)] + [(D, l, mp.mpf("1e-13")) for D, l, m in dd if D >= Dmin]
    for K in Ks:
        c, r, loo = fit(p, K)
        print("Dmin", Dmin, "K", K, [mp.nstr(c[k], 14) for k in range(3)], "large-D max|r|/s", mp.nstr(max(abs(x) for x in r[:len(big)]), 2))
        print("   ", " ".join(f"{float(p[i][0]):.0f}:{float(r[i]) * 1e-13:.0e}" for i in range(len(big), len(p))))
