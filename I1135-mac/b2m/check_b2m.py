"""#1135 item 4: independent check of Lemma B2(M) for def:Mmodel of paper/math (lean/DSS/FastEigenvaluesM.lean).

The model is built here from def:Mmodel's four equations, n = D − 2:
    x c_x = (n − 1)[c(b − 1)],  x b_x = [b[p² + m²]] − (n − 1)[b(b − 1)],
    x² p_x − x[c p_x] = −ωx p_θ + (n − 1)[[c(b − 1)] p] − [c p] + (n/2)[c(p + m)],
    x² m_x + x[c m_x] = −ωx m_θ − (n − 1)[[c(b − 1)] m] + [c m] − (n/2)[c(p + m)],
with p, m on the odd harmonics |μ| ≤ M, b, c on the even |μ| ≤ M + 1 and [·] the projection onto the result's
harmonics. p_x and m_x come from solving the left sides' linear systems. 𝓕₁ = rhs(n = 1) − rhs(n = 0), since the right
sides are affine in n, and its Jacobian 𝒥 at (p, −p, 1, c) is a central difference quotient (60 digits, step 1e-22).

1. Complex coefficients, products by convolution, real c depending on θ (c₋ₖ = c̄ₖ), complex p, M = 1, 3, 5, real and
   complex x. Pass: the eigenvalues of 𝒥 (mp.eig) match, as multisets to 1e-28, λ_u(γᵢ) = γᵢ²/(x(x² − γᵢ²)) at the
   eigenvalues γᵢ of the Hermitian matrix (c_{μ−ν}) (mp.eighe), −1/x #even times and 0 #odd + #even times;
   rank 𝒥 = rank 𝒥² = #odd + #even; 𝒥 kills (ν, −ν, 0, κ); at random h, x δu + 2[[c δb] p] of 𝒥h is Λ_u applied to
   that of h, and δb of 𝒥h is −δb/x; 𝒥 maps (δu, δv) = ([c a], x a) to the one of Λ_u a; Λ_u = ½(A⁻¹ − B⁻¹)[c ·] is
   formed as a matrix.
2. Real fields on a grid of 32 angles, M = 3: the unknowns are the 18 = 8N + 2 real coefficients of cos and sin,
   products are pointwise on the grid and projected by a DFT (no convolution of coefficients), and p, c, x are real.
   Pass: the 18 eigenvalues of the real Jacobian match the same list. This is numerical evidence for the step the Lean
   file leaves unstated (the real system's Jacobian is the real form of the complex one).
3. Non-real c (no symmetry) and complex x: the eigenvalues of 𝒥 match those of the matrix Λ_u, with −1/x and 0
   (charpoly_jac), and rank 𝒥 = rank 𝒥²; constant c: λ_u(c₀) #odd times (charpoly_jac_const).
4. Witnesses (witnesses_b2m.py): each of the 38 statements of review/MustFail1135za.lean is false at the point its
   docstring names (its hypotheses hold and its conclusion fails), exactly in sympy for the scalar model and to 1e-28
   for the harmonic one.

Shared with the Lean proof: def:Mmodel's equations as transcribed, 𝓕₁ as the coefficient of n, the complex
coefficients of parts 1 and 3, and the form of the claimed eigenvalues. Not shared: `jac` and its derivation, the block
structure and the eigenbasis argument of the Lean file; here 𝒥 is a difference quotient of the model and its
eigenvalues come from mp.eig.

    python3 check_b2m.py                 exit 0 iff 1-4 pass
    python3 check_b2m.py --mutate=diag   λ_u(c₀) on every odd harmonic (the per-harmonic reading): must fail
    python3 check_b2m.py --mutate=sign   γ²/(x(x² + γ²)) in place of γ²/(x(x² − γ²)): must fail
    python3 check_b2m.py --mutate=b      λ_b = +1/x in place of −1/x: must fail
    python3 check_b2m.py --mutate=half   the model without its (n/2)[c(p + m)] terms: must fail
    python3 check_b2m.py --mutate=wit    the true statements in place of the mutated ones in 4: must fail
"""
import random
import sys

import mpmath as mp

MUT = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--mutate=")), "")
assert MUT in ("", "diag", "sign", "b", "half", "wit"), MUT
mp.mp.dps = 60
H = mp.mpf(10) ** -22
TOL = mp.mpf(10) ** -28
fails = []


def check(ok, what):
    print(("  ok    " if ok else "  FAIL  ") + what)
    if not ok:
        fails.append(what)


def Od(M):
    return [k for k in range(-M, M + 1) if k % 2]


def Ev(M):
    return [k for k in range(-M - 1, M + 2) if k % 2 == 0]


# ---- the coefficient model: a field is a dict {harmonic: coefficient}

def conv(a, b):
    out = {}
    for i, ai in a.items():
        for j, bj in b.items():
            out[i + j] = out.get(i + j, 0) + ai * bj
    return out


def pr(a, S):
    return {k: a.get(k, mp.mpc(0)) for k in S}


def lc(*terms):
    out = {}
    for s, f in terms:
        for k, v in f.items():
            out[k] = out.get(k, 0) + s * v
    return out


def br(a, b, S):
    """[a b] kept on the harmonics S."""
    return pr(conv(a, b), S)


def opmat(c, M):
    """The matrix of v ↦ [c v] on V, column by column."""
    V = Od(M)
    Cm = mp.matrix(len(V), len(V))
    for j, k in enumerate(V):
        col = br(c, {k: mp.mpf(1)}, V)
        for i, l in enumerate(V):
            Cm[i, j] = col[l]
    return Cm


def unpack(M, y):
    V, W = Od(M), Ev(M)
    nv, nw = len(V), len(W)
    f = lambda off, S: {k: y[off + i] for i, k in enumerate(S)}
    return f(0, V), f(nv, V), f(2 * nv, W), f(2 * nv + nw, W)


def rhs_coef(M, n, x, om, y, half):
    V, W = Od(M), Ev(M)
    p, m, b, c = unpack(M, y)
    one = {0: mp.mpf(1)}
    bm1 = lc((1, b), (-1, one))
    cb = br(c, bm1, W)
    upm = lc((1, p), (1, m))
    hn = 0 if half else mp.mpf(n) / 2
    dth = lambda f: {k: mp.mpc(0, k) * v for k, v in f.items()}
    Rp = lc((-(om * x), dth(p)), (n - 1, br(cb, p, V)), (-1, br(c, p, V)), (hn, br(c, upm, V)))
    Rm = lc((-(om * x), dth(m)), (-(n - 1), br(cb, m, V)), (1, br(c, m, V)), (-hn, br(c, upm, V)))
    Cm, I = opmat(c, M), mp.eye(len(V))
    px = mp.lu_solve(x ** 2 * I - x * Cm, mp.matrix([Rp[k] for k in V]))
    mx = mp.lu_solve(x ** 2 * I + x * Cm, mp.matrix([Rm[k] for k in V]))
    pq = lc((1, conv(p, p)), (1, conv(m, m)))
    bx = lc((1 / x, br(b, pr(pq, W), W)), (-(n - 1) / x, br(b, bm1, W)))
    cx = lc(((n - 1) / x, cb))
    return [px[i] for i in range(len(V))] + [mx[i] for i in range(len(V))] + [bx[k] for k in W] + [cx[k] for k in W]


def F1_coef(M, x, y, half=None):
    half = (MUT == "half") if half is None else half
    om = mp.mpf("3.82")
    r1, r0 = rhs_coef(M, 1, x, om, y, half), rhs_coef(M, 0, x, om, y, half)
    return [a - b for a, b in zip(r1, r0)]


def jacobian(f, y):
    N = len(y)
    J = mp.matrix(N, N)
    for j in range(N):
        yp, ym = list(y), list(y)
        yp[j] += H
        ym[j] -= H
        fp, fm = f(yp), f(ym)
        for i in range(N):
            J[i, j] = (fp[i] - fm[i]) / (2 * H)
    return J


def slow_point(M, p, c):
    """(p, −p, 1, c) as a flat vector."""
    V, W = Od(M), Ev(M)
    return ([p[k] for k in V] + [-p[k] for k in V] + [mp.mpf(1) if k == 0 else mp.mpf(0) for k in W]
            + [c.get(k, mp.mpc(0)) for k in W])


def lam0(x, g):
    """Lean's `lam`, with division by 0 giving 0."""
    d = x * (x ** 2 - g ** 2)
    return 0 if d == 0 else g ** 2 / d


def lam_pred(x, g):
    if MUT == "sign":
        return g ** 2 / (x * (x ** 2 + g ** 2))
    return g ** 2 / (x * (x ** 2 - g ** 2))


def lb_pred(x):
    return 1 / x if MUT == "b" else -1 / x


def match(ev, pred):
    """Largest distance of a greedy matching of the multiset ev to the multiset pred."""
    ev = list(ev)
    if len(ev) != len(pred):
        return mp.inf
    worst = mp.mpf(0)
    for q in pred:
        j = min(range(len(ev)), key=lambda i: abs(ev[i] - q))
        worst = max(worst, abs(ev[j] - q))
        ev.pop(j)
    return worst


def rank(A):
    s = mp.svd_c(A, compute_uv=False)
    return sum(1 for v in s if abs(v) > TOL), min((abs(v) for v in s if abs(v) > TOL), default=mp.inf)


def eigs(J):
    return mp.eig(J, left=False, right=False)


def herm_gammas(M, c):
    V = Od(M)
    Ch = mp.matrix(len(V), len(V))
    for i, mu in enumerate(V):
        for j, nu in enumerate(V):
            Ch[i, j] = c.get(mu - nu, mp.mpc(0))
    return [mp.re(g) for g in mp.eighe(Ch, eigvals_only=True)], Ch


def vnorm(v):
    return max((abs(t) for t in v), default=mp.mpf(0))


def matvec(J, v):
    return [mp.fsum(J[i, j] * v[j] for j in range(len(v))) for i in range(len(v))]


rng = random.Random(1135)


def rnd():
    return mp.mpc(rng.uniform(-1, 1), rng.uniform(-1, 1))


# c₆ = 0.07 − 0.02i in the first run (check_run1.log) put a γ of M = 5 at −0.0099, inside the 0.01 margin of the
# hypotheses; 0.1 − 0.02i moves it to −0.038. c₆ enters only at M ≥ 5.
C_REAL = {0: mp.mpf("0.8"), 2: mp.mpc("0.3", "0.1"), 4: mp.mpc("-0.15", "0.05"), 6: mp.mpc("0.1", "-0.02")}


def real_c(M):
    c = {}
    for k, v in C_REAL.items():
        if k <= M + 1:
            c[k] = mp.mpc(v)
            c[-k] = mp.conj(mp.mpc(v))
    return c


print("1. complex coefficients, real c depending on θ")
for M, xs in ((1, ("2.5", (1.3, 0.4))), (3, ("2.5", "0.9", (1.3, 0.4))), (5, ("2.5", (1.3, 0.4)))):
    V, W = Od(M), Ev(M)
    nv, nw = len(V), len(W)
    c = real_c(M)
    p = {k: rnd() for k in V}
    gam, Ch = herm_gammas(M, c)
    for xv in xs:
        x = mp.mpc(*xv) if isinstance(xv, tuple) else mp.mpf(xv)
        hyp = x != 0 and min(abs(x ** 2 - g ** 2) for g in gam) > mp.mpf("0.01") and min(abs(g) for g in gam) > 0.01
        y0 = slow_point(M, p, c)
        F1 = lambda y: F1_coef(M, x, y)
        f0 = vnorm(F1(y0))
        J = jacobian(F1, y0)
        ev = eigs(J)
        pred = ([lam_pred(x, c[0])] * nv if MUT == "diag" else [lam_pred(x, g) for g in gam]) + \
            [lb_pred(x)] * nw + [mp.mpf(0)] * (nv + nw)
        d = match(ev, pred)
        r1, s1 = rank(J)
        r2, s2 = rank(J * J)
        ker = max(vnorm(matvec(J, [1 if i == j else 0 for i in range(nv)] + [-1 if i == j else 0 for i in range(nv)]
                               + [0] * (2 * nw))) for j in range(nv))
        ker = max(ker, max(vnorm(matvec(J, [0] * (2 * nv + nw) + [1 if i == j else 0 for i in range(nw)]))
                           for j in range(nw)))
        # Λ_u as a matrix, the left coordinate and the right direction
        Cm, I = opmat(c, M), mp.eye(nv)
        Lu = (mp.inverse(x ** 2 * I - x * Cm) - mp.inverse(x ** 2 * I + x * Cm)) * Cm / 2
        pd = p

        def ell(v):
            db = {k: v[2 * nv + i] for i, k in enumerate(W)}
            K = br(br(c, db, W), pd, V)
            return [x * (v[i] + v[nv + i]) + 2 * K[k] for i, k in enumerate(V)]

        h = [rnd() for _ in range(2 * nv + 2 * nw)]
        Jh = matvec(J, h)
        el = max(abs(a - b) for a, b in zip(ell(Jh), matvec(Lu, ell(h))))
        lbv = max(abs(Jh[2 * nv + i] + h[2 * nv + i] / x) for i in range(nw))
        a = [rnd() for _ in range(nv)]

        def Yu(a):
            Ca = matvec(Cm, a)
            return ([(Ca[i] + x * a[i]) / 2 for i in range(nv)] + [(Ca[i] - x * a[i]) / 2 for i in range(nv)]
                    + [0] * (2 * nw))

        yu = max(abs(s - t) for s, t in zip(matvec(J, Yu(a)), Yu(matvec(Lu, a))))
        lu_ev = match(eigs(Lu), [lam0(x, g) for g in gam])
        ok = (hyp and f0 < TOL and d < TOL and r1 == nv + nw and r2 == nv + nw and ker < TOL and el < TOL
              and lbv < TOL and yu < TOL and lu_ev < TOL)
        check(ok, "M %d, x %s: %d×%d, γ = %s; eigenvalues %s, rank 𝒥 %d, 𝒥² %d (least σ %s); kernel %s, "
              "left %s, λ_b row %s, right %s, Λ_u %s"
              % (M, mp.nstr(x, 3), len(y0), len(y0), "(" + ", ".join(mp.nstr(g, 5) for g in gam) + ")",
                 mp.nstr(d, 2), r1, r2, mp.nstr(min(s1, s2), 3), mp.nstr(ker, 2), mp.nstr(el, 2),
                 mp.nstr(lbv, 2), mp.nstr(yu, 2), mp.nstr(lu_ev, 2)))

print("2. real fields on a grid of 32 angles, M = 3")
exec(open(__file__.replace("check_b2m.py", "grid_b2m.py"), encoding="utf-8").read())

print("3. non-real c; constant c")
M = 3
V, W = Od(M), Ev(M)
nv, nw = len(V), len(W)
cz = {0: mp.mpc("0.8", "0.2"), 2: mp.mpc("0.3", "-0.4"), -2: mp.mpc("-0.1", "0.25"), 4: mp.mpc("0.12", "0.07"),
      -4: mp.mpc("0.05", "-0.2")}
x = mp.mpc("1.7", "0.6")
p = {k: rnd() for k in V}
J = jacobian(lambda y: F1_coef(M, x, y), slow_point(M, p, cz))
Cm, I = opmat(cz, M), mp.eye(nv)
Lu = (mp.inverse(x ** 2 * I - x * Cm) - mp.inverse(x ** 2 * I + x * Cm)) * Cm / 2
lus = eigs(Lu)
gz = eigs(Cm)
d = match(eigs(J), list(lus) + [lb_pred(x)] * nw + [mp.mpf(0)] * (nv + nw))
d2 = match(lus, [lam0(x, g) for g in gz])
r1, _ = rank(J)
r2, _ = rank(J * J)
check(d < TOL and d2 < TOL and r1 == r2 == nv + nw and min(abs(g) for g in gz) > mp.mpf("0.01"),
      "non-real c, x %s: eigenvalues of 𝒥 against Λ_u's with −1/x and 0: %s; Λ_u's against λ_u(γᵢ), γᵢ the "
      "eigenvalues of [c ·]: %s; rank 𝒥 %d, 𝒥² %d" % (mp.nstr(x, 3), mp.nstr(d, 2), mp.nstr(d2, 2), r1, r2))
c0 = mp.mpf("0.65")
for x in (mp.mpf("1.4"), mp.mpc("0.5", "-0.3")):
    J = jacobian(lambda y: F1_coef(M, x, y), slow_point(M, p, {0: c0}))
    d = match(eigs(J), [lam_pred(x, c0)] * nv + [lb_pred(x)] * nw + [mp.mpf(0)] * (nv + nw))
    check(d < TOL, "constant c = %s, x %s: eigenvalues against λ_u(c₀) ×%d, −1/x ×%d, 0 ×%d: %s"
          % (c0, mp.nstr(x, 3), nv, nw, nv + nw, mp.nstr(d, 2)))
for MM in (1, 3, 5, 7, 9):
    check(len(Od(MM)) == MM + 1 and len(Ev(MM)) == MM + 2,
          "M %d: #odd %d = M + 1, #even %d = M + 2" % (MM, len(Od(MM)), len(Ev(MM))))

print("4. witnesses of review/MustFail1135za.lean")
exec(open(__file__.replace("check_b2m.py", "witnesses_b2m.py"), encoding="utf-8").read())

print("mutation: %s" % (MUT or "none"))
print("%d failures" % len(fails))
sys.exit(1 if fails else 0)
