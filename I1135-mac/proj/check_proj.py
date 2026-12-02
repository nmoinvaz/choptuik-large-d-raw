"""#1135 item 2: independent check of lean/DSS/Proposition1Proj.lean (def:Mmodel's per-product projection).

1. Agreement. For random orders of definite harmonic parity (S_k, D_k on the odd harmonics |ν| ≤ M, G_k, B_k on the
   even harmonics |ν| ≤ M + 1, Gaussian-integer coefficients, x-degree ≤ 2, orders k ≤ 2) and random ω_k:
   (a) every bracketed product of def:Mmodel's equations has the parity of its result (even in the c and b equations
       and inside [c(b − 1)] and [p² + m²], odd for the outer brackets of the p and m equations);
   (b) the four residuals with each product projected onto the harmonics of its result equal, at every order ε^k,
       k ≤ 4, the residuals with P_M on every product, in exact rational arithmetic;
   (c) those residuals are not zero (the random orders solve nothing, so (b) compares nonzero series).
   For M = 1, 3, 5, three seeds each.
2. Witnesses. At the points named in review/MustFail1135y.lean's docstrings, each mutated statement is false: its
   hypotheses hold and its conclusion fails (31 points; where the point is the solution of `lemmaB1M`, its existence
   is the Lean theorem and the check is the part the mutation breaks, the ansatz D_0 = 2xF against PM0; for
   `solMM_iff` the point is the bare ansatz, truncated, with the structure, and with nonzero residuals).

Shared with the Lean proof: the four equations, transcribed by hand from `Data.EqsPM` (which row 6 checked against
def:Mmodel), with each bracket's parity read from def:Mmodel as `Data.EqsMM` places it. The projections, the products,
the series arithmetic and the parity test are written here anew, as dicts of harmonics; no Lean runs.

    python3 check_proj.py                 exit 0 iff 1 and 2 pass
    python3 check_proj.py --mutate=mixed  an even harmonic e^{2iθ} added to S_1: 1(a) and 1(b) must fail
    python3 check_proj.py --mutate=swap   the odd projection on the even brackets and the even one on the odd: 1(b)
    python3 check_proj.py --mutate=edge   the even projection to |μ| ≤ M in place of M + 1: 1(b) must fail
    python3 check_proj.py --mutate=e0     every witness e^{iθ} replaced by 1 = e^{0iθ}: 2 must fail
"""
import random
import sys
from fractions import Fraction as Fr

MUT = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--mutate=")), "")
assert MUT in ("", "mixed", "swap", "edge", "e0"), MUT
N = 4                                         # orders ε^k, k ≤ N
fails = []


def check(ok, what):
    print(("  ok    " if ok else "  FAIL  ") + what)
    if not ok:
        fails.append(what)


class G:
    """Gaussian rational a + ib."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = Fr(a), Fr(b)

    def __add__(s, o):
        return G(s.a + o.a, s.b + o.b)

    def __sub__(s, o):
        return G(s.a - o.a, s.b - o.b)

    def __mul__(s, o):
        return G(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)

    def __neg__(s):
        return G(-s.a, -s.b)

    def nz(s):
        return s.a != 0 or s.b != 0

    def __eq__(s, o):
        return isinstance(o, G) and s.a == o.a and s.b == o.b

    def __hash__(s):
        return hash((s.a, s.b))


ZERO, ONE, I = G(0), G(1), G(0, 1)

# A series is a dict (k, j, ν) -> G: the coefficient of ε^k x^j e^{iνθ}; zero entries are dropped.


def clean(f):
    return {key: v for key, v in f.items() if v.nz() and key[0] <= N}


def add(f, g, sg=1):
    out = dict(f)
    for key, v in g.items():
        out[key] = out.get(key, ZERO) + (v if sg > 0 else -v)
    return clean(out)


def sub(f, g):
    return add(f, g, -1)


def scale(c, f):
    return clean({key: c * v for key, v in f.items()})


def mul(f, g):
    out = {}
    for (k1, j1, n1), a in f.items():
        for (k2, j2, n2), b in g.items():
            if k1 + k2 <= N:
                key = (k1 + k2, j1 + j2, n1 + n2)
                out[key] = out.get(key, ZERO) + a * b
    return clean(out)


def eps(f, p=1):
    return clean({(k + p, j, n): v for (k, j, n), v in f.items()})


def xs(f):
    return {(k, j + 1, n): v for (k, j, n), v in f.items()}


def xd(f):
    return clean({(k, j, n): G(j) * v for (k, j, n), v in f.items()})


def th(f):
    return clean({(k, j, n): I * G(n) * v for (k, j, n), v in f.items()})


def filt(f, keep):
    return {key: v for key, v in f.items() if keep(key[2])}


def even_keep(M):
    return lambda n: n % 2 == 0 and abs(n) <= (M if MUT == "edge" else M + 1)


def odd_keep(M):
    return lambda n: n % 2 == 1 and abs(n) <= M


def P_keep(M):
    return lambda n: (n % 2 == 0 and abs(n) <= M + 1) or (n % 2 == 1 and abs(n) <= M)


def const(n, c=ONE, k=0, j=0):
    return {(k, j, n): c}


def one_minus_eps(f):
    return sub(f, eps(f))


def residuals(Q, om, br):
    """LHS − RHS of Data.EqsPM's four equations (each multiplied through by ε), with br(parity, product) for every
    projection; parity 0 for the brackets def:Mmodel writes in the c and b equations and inside [c(b − 1)], 1 for the
    outer brackets of the p and m equations."""
    S, D, Gs, B = Q
    Ss = {(k, j, n): v for k in S for (j, n), v in S[k].items()}
    Ds = {(k, j, n): v for k in D for (j, n), v in D[k].items()}
    cs = sub(const(0), {(k, j, n): v for k in Gs for (j, n), v in Gs[k].items()})
    bs = add(const(0), {(k, j, n): v for k in B for (j, n), v in B[k].items()})
    half = G(Fr(1, 2))
    Pf, Mf = scale(half, add(Ss, Ds)), scale(half, sub(Ss, Ds))
    Om = clean({(k, 0, 0): w for k, w in enumerate(om)})
    b1 = sub(bs, const(0))
    cb = br(0, mul(cs, b1))
    r1 = sub(eps(xd(cs)), one_minus_eps(cb))
    r2 = sub(eps(xd(bs)), sub(eps(br(0, mul(bs, br(0, add(mul(Pf, Pf), mul(Mf, Mf))))), 2),
                              one_minus_eps(br(0, mul(bs, b1)))))
    rhs3 = add(add(scale(G(-1), eps(mul(Om, xs(th(Pf))))), one_minus_eps(br(1, mul(cb, Pf)))),
               add(scale(G(-1), eps(br(1, mul(cs, Pf)))), scale(half, br(1, mul(cs, add(Pf, Mf))))))
    r3 = sub(eps(sub(xs(xd(Pf)), br(1, mul(cs, xd(Pf))))), rhs3)
    rhs4 = add(add(scale(G(-1), eps(mul(Om, xs(th(Mf))))), scale(G(-1), one_minus_eps(br(1, mul(cb, Mf))))),
               add(eps(br(1, mul(cs, Mf))), scale(G(Fr(-1, 2)), br(1, mul(cs, add(Pf, Mf))))))
    r4 = sub(eps(add(xs(xd(Mf)), br(1, mul(cs, xd(Mf))))), rhs4)
    return [r1, r2, r3, r4]


def rand_poly(rng, M, parity, deg=2):
    ns = [n for n in range(-(M + 1), M + 2) if n % 2 == parity and abs(n) <= (M if parity else M + 1)]
    out = {}
    for j in range(deg + 1):
        for n in ns:
            if rng.random() < 0.7:
                out[(j, n)] = G(rng.randint(-3, 3), rng.randint(-3, 3))
    return out


def rand_Q(rng, M, K=2):
    S = {k: rand_poly(rng, M, 1) for k in range(K + 1)}
    D = {k: rand_poly(rng, M, 1) for k in range(K + 1)}
    Gs = {k: rand_poly(rng, M, 0) for k in range(K + 1)}
    B = {k: rand_poly(rng, M, 0) for k in range(K + 1)}
    if MUT == "mixed":
        S[1][(1, 2)] = G(1)
    return S, D, Gs, B


print("1. per-product projection = P_M on every product, on orders of definite parity")
for M in (1, 3, 5):
    for seed in range(3):
        rng = random.Random(1000 * M + seed)
        Q = rand_Q(rng, M)
        om = [G(rng.randint(-3, 3), 0) for _ in range(N + 1)]
        bad = []

        def br_mm(par, f, M=M, bad=bad):
            if any(n % 2 != par for (_, _, n) in f):
                bad.append(par)
            if MUT == "swap":
                par = 1 - par
            return filt(f, even_keep(M) if par == 0 else odd_keep(M))

        def br_pm(par, f, M=M):
            return filt(f, P_keep(M))

        rm = residuals(Q, om, br_mm)
        rp = residuals(Q, om, br_pm)
        check(not bad, "M %d, seed %d: (a) every bracketed product has its result's parity (%d off)" % (M, seed, len(bad)))
        eq = [sub(a, b) == {} for a, b in zip(rm, rp)]
        check(all(eq), "M %d, seed %d: (b) the four residuals agree at every order k <= %d: %s" % (M, seed, N, eq))
        sizes = [len(r) for r in rp]
        check(all(sizes), "M %d, seed %d: (c) nonzero coefficients of the residuals: %s" % (M, seed, sizes))

print("2. witnesses of review/MustFail1135y.lean")
e1 = const(0 if MUT == "e0" else 1)                    # e^{iθ}, as a constant series


def in_class(f, h):
    return all(n % 2 == h for (_, _, n) in f)


def tp(f):
    """The ε^0 x^0 coefficient as a dict ν -> G (an element of TP)."""
    return {n: v for (k, j, n), v in f.items() if k == 0 and j == 0}


def basis(n):
    return const(n)


W = {}
W["add"] = in_class(e1, 1) and in_class({}, 1) and not in_class(add(e1, {}), 0)
W["sub"] = in_class(e1, 1) and not in_class(sub(e1, {}), 0)
W["smul"] = in_class(e1, 1) and not in_class(scale(ONE, e1), 0)
W["mul"] = in_class(e1, 1) and not in_class(mul(e1, e1), 1)
xe1 = const(0 if MUT == "e0" else 1, j=1)
W["xd"] = in_class(xe1, 1) and xd(xe1) == xe1 and not in_class(xd(xe1), 0)
W["one"] = not in_class(const(0), 1)
mk = {(k, 0, 0 if MUT == "e0" else 1): ONE for k in range(N + 1)}
W["mk"] = in_class(mk, 1) and not in_class(mk, 0)
W["cwm_into"] = all(in_class(filt(basis(n), odd_keep(1)), 1) for n in range(-8, 9)) and \
    filt(e1, odd_keep(1)) == e1 and not in_class(filt(e1, odd_keep(1)), 0)
W["cwm_congr"] = all(filt(basis(n), P_keep(1)) == filt(basis(n), even_keep(1)) for n in range(-10, 11, 2)) and \
    in_class(e1, 1) and filt(e1, P_keep(1)) != filt(e1, even_keep(1))
W["zmod2_cases"] = 1 % 2 != 0 and 1 % 2 != 2 % 2
W["P_mem"] = in_class(e1, 1) and filt(e1, P_keep(1)) == e1 and not in_class(e1, 0)
W["F_mem"] = filt(e1, odd_keep(1)) == e1 and not in_class(e1, 0)
W["K_mem"] = filt(e1, odd_keep(1)) == e1 and not in_class(e1, 0)
W["good"] = not in_class(const(0), 1)
r01 = add(const(0), e1)
W["P_add"] = in_class(const(0), 0) and in_class(e1, 1) and \
    filt(r01, P_keep(1)) != add(filt(const(0), odd_keep(1)), filt(e1, even_keep(1)))
W["proj"] = filt(e1, odd_keep(1)) == e1 and filt(e1, even_keep(1)) != e1
S0 = {0: {(j, n): v for (k, j, n), v in e1.items()}}
Qw = (S0, {0: {}}, {0: {}}, {0: {}})
zero_om = [ZERO] * (N + 1)
r_sw = residuals(Qw, zero_om, lambda par, f: filt(f, odd_keep(1) if par == 0 else even_keep(1)))
r_pm = residuals(Qw, zero_om, lambda par, f: filt(f, P_keep(1)))
W["eqsMM_iff"] = in_class(e1, 1) and all(r == {} for r in r_sw) and r_pm[1] != {}
W["par_of_truncMM"] = filt(e1, odd_keep(1)) == e1 and not in_class(e1, 0)
W["truncMM_iff"] = filt(e1, P_keep(1)) == e1 and filt(e1, even_keep(1)) != e1
D0 = scale(G(2), const(0 if MUT == "e0" else 1, j=1))                    # the ansatz D_0 = 2xF, F = e^{iθ}
Da = {0: {(j, n): v for (k, j, n), v in D0.items()}}                     # the bare ansatz: D_0 = 2xF, the rest 0
Qa = ({0: {}}, Da, {0: {}}, {0: {}})
ra_pm = residuals(Qa, zero_om, lambda par, f: filt(f, P_keep(1)))
ra_mm = residuals(Qa, zero_om, lambda par, f: filt(f, odd_keep(1) if par == 1 else even_keep(1)))
W["solMM_iff"] = filt(e1, odd_keep(1)) == e1 and filt(D0, P_keep(1)) == D0 and in_class(D0, 1) and \
    any(r != {} for r in ra_pm) and any(r != {} for r in ra_mm)
for nm in ("solMM_iff_sol", "lemmaB1M_MM", "mmodel_existsUnique", "mmodel_sol_iff"):
    W[nm] = filt(e1, odd_keep(1)) == e1 and filt(D0, P_keep(1)) == D0 and filt(D0, even_keep(1)) != D0
c_nu = {n: G(n) for n in range(-5, 6)}
fe1 = {n: c_nu[n] * v for n, v in tp(e1).items()}
W["coeff_fmul"] = fe1.get(1, ZERO).a != (c_nu[2] * tp(e1).get(1, ZERO)).a
em1 = const(0 if MUT == "e0" else -1)
W["tp_ext"] = all(tp(e1).get(n, ZERO).a == tp(em1).get(-n, ZERO).a for n in range(-5, 6)) and e1 != em1
W["mem_Htp"] = in_class(e1, 1) and not in_class(e1, 0)
W["tp_grading"] = not in_class(const(0), 1)
W["fmul_mem"] = filt(e1, lambda n: n % 2 == 1) == e1 and not in_class(e1, 0)
W["zmod2_ne"] = 2 % 2 == 0
e3 = const(3)
W["tp_split"] = in_class(e3, 1) and filt(e3, P_keep(1)) == {} and filt(e3, odd_keep(3)) == e3
for nm, ok in W.items():
    check(ok, "%s: the mutated statement is false at its docstring's point" % nm)
check(len(W) == 31, "%d witnesses (31 breaks)" % len(W))

print("mutation: %s" % (MUT or "none"))
print("%d failures" % len(fails))
sys.exit(1 if fails else 0)
