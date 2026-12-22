"""separate the late families of tuned harmonic mu: X_l = sum_k T^k_l (c_k0 + c_k1/l + ...), own family with one constant"""
import sys, time, os, pickle
sys.path.insert(0, "../../choptuik-large-d/solver/inner_amp")
import mpmath as mp, amp_flint as AF
mp.mp.dps = 80
J, prec = int(sys.argv[1]), int(sys.argv[2])
F = f"{os.path.dirname(os.path.abspath(__file__))}/latefam_{J}_{prec}.pkl"
if not os.path.exists(F):
    A = AF.Amp(1.0, 5, J, prec=prec, dps=80); A.run(verbose=False)
    pickle.dump((AF.to_mp(A.w).real, {m: [AF.to_mp(r[A.H + m]) for r in A.d[m]] for m in (3, 5)}), open(F, "wb"))
w, Xs = pickle.load(open(F, "rb"))
def T(k, l):
    a, b = (1 + 1j * k * w) / 2, (2 + 1j * k * w) / 2
    return mp.exp(mp.loggamma(a + l) - mp.loggamma(a) + mp.loggamma(b + l) - mp.loggamma(b) - mp.loggamma(l + 1))
def chg(X, k, a=None, b=None):
    q = [X(l) / T(k, l) for l in (J // 2, J)]
    return mp.nstr(abs(q[1] - q[0]) / abs(q[1]), 3)
for mu, X in Xs.items():
    for n in (6, 8, 10):
        basis = [(1, p) for p in range(n)] + ([(3, p) for p in range(n)] if mu == 5 else []) + [(mu, 0)]
        N = len(basis); pts = [int(J // 5 + i * (J - J // 5 - 7) / (N - 1)) for i in range(N)]
        M = mp.matrix(N, N); r = mp.matrix(N, 1)
        for i, l in enumerate(pts):
            for c, (k, p) in enumerate(basis): M[i, c] = T(k, l) / T(1, l) * mp.mpf(J // 5) ** p / mp.mpf(l) ** p
            r[i] = X[l] / T(1, l)
        s = mp.lu_solve(M, r); test = [J // 5 + 3 + 7 * i for i in range(20)] + [J - 1, J]
        err = max(abs(sum(s[c] * T(k, l) * mp.mpf(J // 5) ** p / mp.mpf(l) ** p for c, (k, p) in enumerate(basis)) / T(1, l) - X[l] / T(1, l)) for l in test)
        own = s[N - 1]; o = {k: s[basis.index((k, 0))] for k in ((1, 3) if mu == 5 else (1,))}
        print(f"mu {mu} n {n}: at l = J, parts over T^1: " + ", ".join(f"fam {k} {mp.nstr(abs(v * T(k, J) / T(1, J)), 6)}" for k, v in o.items()) + f", own {mp.nstr(abs(own * T(mu, J) / T(1, J)), 4)}; misfit {mp.nstr(err, 2)}; own rest / X0 {mp.nstr(abs(own / X[0]), 3)}")
    Y = lambda l: X[l] - own * T(mu, l)
    print(f"mu {mu}: change J/2 to J with the own rest removed: " + ", ".join(f"family {k}: {chg(Y, k)}" for k in (1, 3, 5)) + f"; as computed, family 1: {chg(lambda l: X[l], 1)}")
