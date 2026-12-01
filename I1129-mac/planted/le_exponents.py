"""#1129, the Taylor-step route for band 1 (t5): L_E's homogeneous exponents at t = 0 and their growth along t (sympy).
L is the linearization of mobius_mp's five equations about a solution Y, in the Moebius t (z = (1 - t)/(1 + a t)):
  X:   om De X - (n-1) X - q X - q,  q = (U U + z V V)/2 - c U V
  G:   G + G X + (n-1) c X
  C:   h c_t + G/2
  A+B: 2h(c-1) U_t + 2(hc - e) V_t + om Do (U + zV) - G(U+V) + zV - (n-1) c U
  A:   -2h (U_t - c V_t) + om Do U - G V
with h = (1 - t)(1 + a t)/(1 + a), e = (1 - t)^2/(1 + a), n = 2N. L_E f = E^-1 L[E f], E = E_N = ((1 + a) t/(1 - t))^N.
Checks (PASS/FAIL each; exit 1 on any FAIL):
  1. coefficients: h - e = t (1 - t), z = (1-t)/(1+at), (1+a) t/(1-t) = (1-z)/z (E is a function of z alone, 1 at z 1/2),
     d ln E/dt = N/(t (1 - t)) > 0 on (0, 1); so L_E is L with d_t -> d_t + N/(t(1-t)) on U, V, c (the fields
     carrying t-derivatives), exactly
  2. L's indicial equation at t = 0 (perturbation t^k (u, v, x, g, gam) + O(t^(k+1)) about any background analytic at
     t = 0 with c(0) = 1; c_1 from C at t = 0; one harmonic, om Do -> i lam, om De -> i mu, background theta-independent):
     orders t^(k-1) of A and C give k (u - v) = 0 and k gam = 0; order t^k of A+B with u = v is
     [k (1 - G_0) + i lam - G_0 - (n/2 - 1)] u = 0 (mobius_mp's P_k operator); the background U_0, V_0, X_0 drop out.
     Exponents: sigma = (n/2 - 1 + G_0 - i lam)/(1 - G_0) and 0 (twice: Q_0 = U_0 - V_0 and c_0 free)
  3. L_E's, from L_E itself (f = t^kappa (...), E written out): the leading equations are those of check 2 at
     k = kappa + N, exactly, so the exponents are {sigma - N, -N, -N}; Re(sigma - N) = (G_0 (N+1) - 1)/(1 - G_0)
     (2.6 at N G_0 = 3.6). The analytic solution (kappa = j >= 0) is unique: I(j + N) is singular only at j + N = 0 or
     sigma, and sigma is not real for lam != 0 (odd harmonics), so A_1 has no free constant
  4. large-N rates along t: with f = exp(N int rho dt) phi, the O(N) part of (A, A+B, C) at c = 1 is
     N [[-2 h rho, 2 h rho, 0], [-2, 2 (h - e) rho, 0], [0, 0, h rho]] (X, G slaved: their O(N) parts are algebraic);
     L's roots rho in {0, 0, 1/(t(1-t))} (slow, c-type, fast = d ln w/dt), L_E's {-1/(t(1-t)), -1/(t(1-t)), 0}; the
     two decaying roots give E(t_0)/E(t) from t_0 out to t (< 1 for t > t_0: damped outward) and E(t_J)/E(t) inward
     from t_J (> 1: amplified, the control), and the fast/E root has no O(N) part (its O(1) part is sigma - N at t = 0)
Controls: --mutate=conj (E = 1: L itself) must FAIL checks 3 and 4; --mutate=sign (E -> E^-1) must FAIL checks 1, 3, 4.
Usage: le_exponents.py [--mutate=conj|sign]"""
import sys

import sympy as sp

MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")
assert MUT in ("", "conj", "sign"), MUT
results = []


def report(k, name, ok):
    results.append(bool(ok))
    print("%d. %-100s %s" % (k, name, "PASS" if ok else "FAIL"), flush=True)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


t, a, N = sp.symbols("t a N", positive=True)
k, kap = sp.symbols("k kappa")
lam, mu = sp.symbols("lambda mu", real=True)
n = 2 * N
h = (1 - t) * (1 + a * t) / (1 + a)
e = (1 - t) ** 2 / (1 + a)
z = (1 - t) / (1 + a * t)
Ez = {"": N, "conj": 0, "sign": -N}[MUT]  # the power of E used for the conjugation
E = ((1 + a) * t / (1 - t)) ** Ez
lnE = Ez * sp.log((1 + a) * t / (1 - t))

# 1. coefficients and the conjugation's log-derivative
ok1 = zero(h - e - t * (1 - t))
zz = sp.Symbol("z", positive=True)
ok1 &= zero(((1 + a) * t / (1 - t)).subs(t, (1 - zz) / (1 + a * zz)) - (1 - zz) / zz)
ok1 &= zero(sp.diff(lnE, t) - N / (t * (1 - t)))
ok1 &= zero(z.subs(t, sp.Rational(1, 1) / (2 + a)) - sp.Rational(1, 2))
ff = sp.Function("f")(t)
ok1 &= zero(sp.simplify(sp.diff(E * ff, t) / E - sp.diff(ff, t) - N / (t * (1 - t)) * ff))
report(1, "h - e = t(1-t); (1+a)t/(1-t) = (1-z)/z; d ln E/dt = N/(t(1-t)) > 0; t_J = 1/(2+a) is z 1/2", ok1)


# the linearization of the five equations about a background (U_b, ..., G_b), applied to a perturbation (dU, ...)
def lin(B, P, dP):
    """B, P: dicts of background and perturbation expressions in t; dP: perturbation t-derivatives (U, V, c).
    The theta operators act on the perturbation as om Do -> i lam, om De -> i mu (one harmonic)."""
    U, V, X, c, G = (B[f] for f in "UVXcG")
    dU, dV, dX, dc, dG = (P[f] for f in "UVXcG")
    Ut, Vt = sp.diff(U, t), sp.diff(V, t)
    q = (U * U + z * V * V) / 2 - c * U * V
    dq = U * dU + z * V * dV - dc * U * V - c * (dU * V + U * dV)
    rX = sp.I * mu * dX - (n - 1) * dX - dq * X - q * dX - dq
    rG = dG + dG * X + G * dX + (n - 1) * (dc * X + c * dX)
    rC = h * dP["c"] + dG / 2
    rAB = (2 * h * (dc * Ut + (c - 1) * dP["U"]) + 2 * (h * dc * Vt + (h * c - e) * dP["V"])
           + sp.I * lam * (dU + z * dV) - dG * (U + V) - G * (dU + dV) + z * dV - (n - 1) * (dc * U + c * dU))
    rA = -2 * h * (dP["U"] - dc * Vt - c * dP["V"]) + sp.I * lam * dU - dG * V - G * dV
    return dict(X=rX, G=rG, C=rC, AB=rAB, A=rA)


U0, U1, V0, V1, X0, X1, G0, G1, c2 = sp.symbols("U0 U1 V0 V1 X0 X1 G0 G1 c2")
c1 = -G0 * (1 + a) / 2  # C at t = 0: h(0) c_1 + G_0/2 = 0
Bg = dict(U=U0 + U1 * t, V=V0 + V1 * t, X=X0 + X1 * t, c=1 + c1 * t + c2 * t**2, G=G0 + G1 * t)
amp = {f: sp.symbols(f + "0p " + f + "1p") for f in "UVXcG"}


def indicial(pw, conj):
    """leading equations for the perturbation t^pw (sum_i amp_i t^i): of L, or with conj of L_E, applied as
    L_E f = L[E f]/E = lin(B, f, f_t + (ln E)' f) (L is linear in the perturbation; check 1 verifies the derivative)"""
    P, dP = {}, {}
    for f in "UVXcG":
        P[f] = t**pw * (amp[f][0] + amp[f][1] * t)
    for f in "UVc":
        dP[f] = sp.diff(P[f], t) + (sp.diff(lnE, t) * P[f] if conj else 0)
    R = lin(Bg, P, dP)
    return {eq: sp.expand(sp.powsimp(sp.expand(r / t**pw), force=True)) for eq, r in R.items()}


def leading(r, order):
    """coefficient of t^order in the Laurent expansion at t = 0 of r (a rational function of t)"""
    return sp.simplify(sp.series(r, t, 0, order + 1).removeO().coeff(t, order)) if order >= 0 else \
        sp.simplify(sp.series(r * t ** (-order), t, 0, 1).removeO().subs(t, 0))


# 2. L's indicial equation at t = 0
RL = indicial(k, False)
u0, v0, x0, g0p, gam0 = amp["U"][0], amp["V"][0], amp["X"][0], amp["G"][0], amp["c"][0]
A_m1 = leading(RL["A"], -1)
C_m1 = leading(RL["C"], -1)
ok2 = zero(A_m1 + 2 * k * (u0 - v0) / (1 + a)) and zero(C_m1 - k * gam0 / (1 + a))
# with u = v and gam = 0 (k != 0), the algebraic rows at t^0 slave x and g, and A+B's t^0 is the P-operator
sub = {v0: u0, gam0: 0}
X_0 = leading(RL["X"], 0).subs(sub)
G_0 = leading(RL["G"], 0).subs(sub)
sol = sp.solve([X_0, G_0], [x0, g0p], dict=True)
ok2 &= len(sol) == 1
AB_0 = sp.simplify(leading(RL["AB"], 0).subs(sub).subs(sol[0]))
Pop = (k * (1 - G0) + sp.I * lam - G0 - (n / 2 - 1)) * 2 * u0
ok2 &= zero(AB_0 - Pop)
ok2 &= not any(AB_0.has(s) for s in (U0, V0, X0, U1, V1, X1, G1, c2))
sig = (n / 2 - 1 + G0 - sp.I * lam) / (1 - G0)
roots = sp.solve(sp.Eq(Pop / u0, 0), k)
ok2 &= len(roots) == 1 and zero(roots[0] - sig)
report(2, "L at t = 0: k(u-v) = 0, k gam = 0; A+B: [k(1-G0) + i lam - G0 - (n/2-1)] u = 0; exponents sigma, 0, 0", ok2)

# 3. L_E's indicial equation from L_E itself: f = t^kappa (...), the perturbation E f
RE = indicial(kap, True)
A_m1E = leading(RE["A"], -1)
C_m1E = leading(RE["C"], -1)
ok3 = zero(A_m1E - A_m1.subs(k, kap + N)) and zero(C_m1E - C_m1.subs(k, kap + N))
X_0E = leading(RE["X"], 0).subs(sub)
G_0E = leading(RE["G"], 0).subs(sub)
solE = sp.solve([X_0E, G_0E], [x0, g0p], dict=True)
ok3 &= len(solE) == 1
AB_0E = sp.simplify(leading(RE["AB"], 0).subs(sub).subs(solE[0]))
ok3 &= zero(AB_0E - Pop.subs(k, kap + N))
rootsE = sp.solve(sp.Eq(AB_0E / u0, 0), kap)
ok3 &= len(rootsE) == 1 and zero(rootsE[0] - (sig - N))
# the regular exponents: A and C's t^-1 rows vanish at kappa = -N only
ok3 &= sp.solve(sp.Eq(A_m1E.subs(u0, v0 + 1), 0), kap) == [-N]
G0r = sp.Symbol("G0r", real=True)  # the background G_0 is real (a real field at t = 0)
sNr = (sig - N).subs(G0, G0r)
ok3 &= zero(sp.re(sp.expand_complex(sNr)) - (G0r * (N + 1) - 1) / (1 - G0r))
ok3 &= zero(sp.im(sp.expand_complex(sNr)) + lam / (1 - G0r))
report(3, "L_E at t = 0: the equations of check 2 at k = kappa + N; exponents {sigma - N, -N, -N}; A_1 has no free "
          "constant", ok3)
G0v = sp.Rational(36, 10) / 124
print("   Re(sigma - N) at N G_0 = 3.6, N = 124: %.3f; at N = 499 (N G_0 = 3.6): %.3f" % (
    float(((G0 * (N + 1) - 1) / (1 - G0)).subs({G0: G0v, N: 124})),
    float(((G0 * (N + 1) - 1) / (1 - G0)).subs({G0: sp.Rational(36, 10) / 499, N: 499}))), flush=True)

# 4. the large-N rates along t
rho = sp.Symbol("rho")
nu = sp.Symbol("nu", positive=True)  # 1/N, for the limit
cN = sp.Symbol("c", positive=True)
# O(N) part of (A, A+B, C) for f = exp(N int rho) phi at a background with c = 1 + O(1/N), G = O(1/N),
# U, V = O(N^-1/2) (#1126); X, G perturbations are slaved (algebraic rows), so their O(N) parts do not enter.
# L's derivative coefficients on (U_t, V_t, c_t): A (-2h, 2hc, 0), A+B (2h(c-1), 2(hc-e), 0), C (0, 0, h);
# the O(N) zeroth-order terms: A+B -(n-1) c U.
Dcoef = sp.Matrix([[-2 * h, 2 * h * cN, 0], [2 * h * (cN - 1), 2 * (h * cN - e), 0], [0, 0, h]])
Z0 = sp.Matrix([[0, 0, 0], [-(n - 1) * cN, 0, 0], [0, 0, 0]])
shift = sp.diff(lnE, t)  # L_E: d_t -> d_t + d ln E/dt
Mrho = (Dcoef * (N * rho + shift) + Z0) / N
Mrho = sp.Matrix(3, 3, lambda i, j: sp.limit(Mrho[i, j].subs(cN, 1), N, sp.oo))
detM = sp.factor(Mrho.det())
mult = sp.roots(sp.Poly(sp.numer(sp.together(detM)), rho))
decay = -1 / (t * (1 - t))
m_dec = sum(m for r, m in mult.items() if zero(r - decay))
m_0 = sum(m for r, m in mult.items() if zero(r))
ok4 = m_dec == 2 and m_0 == 1 and sum(mult.values()) == 3
# the slow/E and c/E gain from t0 out to t is E(t0)/E(t) = exp(-N int 1/(s(1-s))) < 1, and inward its inverse
t0s, t1s = sp.symbols("t_0 t_1", positive=True)
gain = sp.simplify(sp.integrate(N * decay.subs(t, sp.Symbol("s")), (sp.Symbol("s"), t0s, t1s)))
Eof = lambda tt: ((1 + a) * tt / (1 - tt)) ** N
ok4 &= zero(sp.simplify(sp.exp(gain) - Eof(t0s) / Eof(t1s)).subs({a: 2, N: 7, t0s: sp.Rational(1, 30),
                                                                    t1s: sp.Rational(1, 4)}))
ok4 &= sp.simplify(decay) != 0 and all(float(decay.subs(t, tv)) < 0 for tv in (0.01, 0.1, 0.25, 0.5, 0.9))
report(4, "large-N rates: L_E's roots {-1/(t(1-t)) twice, 0}: slow/E and c/E decay outward by E(t0)/E(t)", ok4)
print("   det of the O(N) block:", detM, flush=True)
print("   L_E's roots:", {sp.simplify(r): m for r, m in mult.items()}, flush=True)

if MUT:
    bad = [i + 1 for i, r in enumerate(results) if not r]
    need = {"conj": {3, 4}, "sign": {1, 3, 4}}[MUT]
    fired = need <= set(bad)
    print("control --mutate=%s: checks %s FAILED; %s" % (MUT, bad, "fired as required" if fired else "DID NOT FIRE"))
    sys.exit(0 if fired else 1)
print("all PASS" if all(results) else "FAIL", flush=True)
sys.exit(0 if all(results) else 1)
