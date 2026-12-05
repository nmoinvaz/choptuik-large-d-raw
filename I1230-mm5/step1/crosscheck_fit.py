"""#1230: an independent check of fit_real.py's predictions. Shares with fitlib.py only mpmath and the data: here the basis is
monomials in u = x / x(D = 250), solved by mp.qr_solve (fitlib: Chebyshev basis, normal equations with an explicit inverse),
and every leave-one-out error is a brute-force refit without that point (fitlib: the hat-matrix shortcut e / (1 - h)).
  ~/venv-i1157/bin/python -I crosscheck_fit.py coords_all.json fit_real.json [--mutate=degree] [--tol=1e-30]
For each fitted coordinate: the prediction at the target at fitlib's degree and each LOO error must agree with fit_real's to
tol (relative to the coordinate's size). --mutate=degree uses degree + 1: the check must FAIL (exit 1)."""
import json, sys
import mpmath as mp

mp.mp.dps = 200
pos = [a for a in sys.argv[1:] if not a.startswith("--")]
arg = lambda n, d: next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{n}=")), d)
tol = mp.mpf(arg("tol", "1e-30"))
mut = arg("mutate", "")
cj = json.load(open(pos[0]))
fr = json.load(open(pos[1]))
T = fr["target"]
X0 = mp.mpf(1) / 249


def u(D):
    return (1 / (mp.mpf(D) - 1)) / X0


def lsq_predict(Ds, ys, d, Dt):
    A = mp.matrix(len(Ds), d + 1)
    for i, D in enumerate(Ds):
        for j in range(d + 1):
            A[i, j] = u(D) ** j
    coef = mp.qr_solve(A, mp.matrix(ys))[0]
    return mp.fsum(coef[j] * u(Dt) ** j for j in range(d + 1))


worst, bad = mp.mpf(0), []
for r in fr["rows"]:
    if "note" in r:
        continue
    k, d = r["k"], r["degree"] + (1 if mut == "degree" else 0)
    if d > r["n"] - 2:
        continue  # the mutated degree leaves no room for the leave-one-out refits
    fitD = [D for D in cj["Ds"] if D != T and cj["avail"][k][str(D)]]
    ys = [mp.mpf(cj["c"][str(D)][k]) for D in fitD]
    size = mp.sqrt(mp.fsum(y * y for y in ys) / len(ys))
    pred = lsq_predict(fitD, ys, d, T)
    stored = mp.mpf(cj["c"][str(T)][k])
    a_new = pred - stored
    a_old = mp.mpf(r["a"])
    rel6 = abs(a_new - a_old) / abs(a_old) if a_old != 0 else abs(a_new)  # a is kept to 40 digits
    loo_new = {}
    for i, D in enumerate(fitD):
        rest = [(DD, y) for DD, y in zip(fitD, ys) if DD != D]
        loo_new[D] = ys[i] - lsq_predict([x for x, _ in rest], [y for _, y in rest], d, D)
    loo_old = {int(D): mp.mpf(e) for D, e in fr["loo"][str(k)]}
    relloo = max(abs(loo_new[D] - loo_old[D]) / abs(loo_old[D]) for D in fitD if loo_old[D] != 0)
    ok = rel6 < tol and relloo < tol
    worst = max(worst, rel6, relloo)
    print(f"v{k:02d} n {len(fitD):2d} degree {d}: |a_new - a|/|a| {mp.nstr(rel6, 3)}; max LOO relative difference {mp.nstr(relloo, 3)}  {'ok' if ok else 'DIFFERS'}")
    if not ok:
        bad.append(k)
print(f"worst {mp.nstr(worst, 3)} (bar {mp.nstr(tol, 2)}; fit_real keeps 40 digits); mismatching coordinates: {bad or 'none'}")
sys.exit(1 if bad else 0)
