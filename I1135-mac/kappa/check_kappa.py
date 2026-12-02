"""#1135 item 3: independent check of Lemma B5.1 (3)-(4) and eq:kappa of paper/math (lean/DSS/LemmaB51Kappa.lean).

Test data: F(φ) = 2.72 sin φ + 0.22 sin 3φ, <F²> its mean square, Π(φ) = (1/ω) ∫_0^φ (F² - <F²>), each by quadrature.

1. Gauge. On 0 < x < 1, eq:transportsol's integral ∫_0^x 2t F(θ0 + ω ln(1 - t²))² / (1 - t²) dt equals
   -<F²> ln(1 - x²) - (Π(θ0 + ω ln(1 - x²)) - Π(θ0)) (40 digits; 12 points).
2. Continuation. The outer fast mode δy = e^{-nΦ}(A - B), with B = (1 - x)/(1 + x) A, A from eq:transportsol and
   A0(θ0) = e^{iμθ0} e^{Π(θ0)} (the gauge Ã0 = A0 e^{-Π} = e^{iμθ0}), and δσ = √n e^{-nΦ}(A + B), are continued from
   x = 1/2 along a polygonal path through the upper (lower) half plane to x = √n ξ, at fixed real θ. Φ and ln(1 - x²)
   at the end are quadratures of their derivatives along the path; inside the integral, ln(1 - t²) is continued
   segment by segment, as Log((1 - t)/(1 - a)) + Log((1 + t)/(1 + a)) from the segment's start a, which is continuous
   on a straight segment that avoids ±1, and its endpoint values are checked against the quadratures. At the end,
   δy / (Y_in κ) and δσ / (Y_in κ z^{-1/2}) are 1 + r with
       |r| ≤ 1/(n|ξ|⁴) + 3|c|/(n|ξ|²) (1 + 1/(n|ξ|⁴)),   c = <F²> - 1 - iμω,
   for n|ξ|² ≥ 2, n|ξ|⁴ ≥ 1, 3|c| ≤ 2n|ξ|² and |ξ| ≤ 1, where z = ξ², θ0_in = θ - 2ω ln ξ,
       Y_in = e^{-1/(2z)} z^{<F²>} e^{Π(θ)} e^{iμθ0_in},
       κ^± = -2 e^{∓inπ/2} e^{∓iπ<F²>} n^{<F²> - iμω} e^{∓πμω},
   principal powers and logarithms (Re ξ > 0). 48 points: n = 57.5, 203.25, 1001.5, both sides, μ = -3, -1, 0, 1, 3,
   ω = 3.82 and 1.3.

Shared with the Lean proof: the formulas of the paper (eq:Phi, eq:transportsol, δm/δp, eq:kappa, eq:label) and the
bound's form. The continuation is done here by quadrature along paths, not by the closed forms of the Lean file.

3. Witnesses: each of the 38 statements of review/MustFail1135z.lean is false at the point its docstring names
   (its hypotheses hold there and its conclusion fails), evaluated here in 40 digits.
4. |ξ| > 1 (numerical evidence, not a pass criterion): at n = 1001.5, μ = 1, ω = 3.82, arg ξ = 0.7, |r|·n|ξ|⁴ grows
   like |ξ|² while |r|·n|ξ|² stays bounded, so eq:kappa's O(1/(n|z|²)) needs |z| ≲ 1; past that the error is
   O(1/(n|z|)).

    python3 check_kappa.py                  exit 0 iff 1, 2 and 3 pass
    python3 check_kappa.py --mutate=stokes  κ without e^{∓πμω}: 2 must fail
    python3 check_kappa.py --mutate=grav    e^{±iπ<F²>} in place of e^{∓iπ<F²>}: 2 must fail
    python3 check_kappa.py --mutate=nexp    n^{<F²> + iμω} in place of n^{<F²> - iμω}: 2 must fail
    python3 check_kappa.py --mutate=half    κ without e^{∓inπ/2}: 2 must fail
    python3 check_kappa.py --mutate=gauge   Π with the opposite sign in 1: 1 must fail
    python3 check_kappa.py --mutate=wit     the true statements in place of the mutated ones in 3: 3 must fail
"""
import random
import sys

import mpmath as mp

MUT = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--mutate=")), "")
assert MUT in ("", "stokes", "grav", "nexp", "half", "gauge", "wit"), MUT
mp.mp.dps = 60
fails = []


def check(ok, what):
    print(("  ok    " if ok else "  FAIL  ") + what)
    if not ok:
        fails.append(what)


def F(p):
    return mp.mpf("2.72") * mp.sin(p) + mp.mpf("0.22") * mp.sin(3 * p)


A2 = mp.quad(lambda p: F(p) ** 2, [0, mp.pi, 2 * mp.pi]) / (2 * mp.pi)       # <F²>


def Pi(p, om):
    """Π(p) = (1/ω) ∫_0^p (F² - <F²>), along the straight line from 0 (the integrand is entire)."""
    return mp.quad(lambda t: (F(t * p) ** 2 - A2) * p, [0, 1]) / om


def segquad(g, a, b):
    return mp.quad(lambda s: g(a + s * (b - a)) * (b - a), [0, 1])


print("<F²> = %s" % mp.nstr(A2, 15))
print("1. gauge: eq:transportsol's integral in closed form on 0 < x < 1")
rng = random.Random(1135)
for om in (mp.mpf("3.82"), mp.mpf("1.3")):
    for _ in range(6):
        x = mp.mpf(rng.uniform(0.05, 0.95))
        th0 = mp.mpf(rng.uniform(0, 6.3))
        lhs = mp.quad(lambda t: 2 * t * F(th0 + om * mp.log(1 - t ** 2)) ** 2 / (1 - t ** 2), [0, x])
        sg = -1 if MUT == "gauge" else 1
        rhs = -A2 * mp.log(1 - x ** 2) - sg * (Pi(th0 + om * mp.log(1 - x ** 2), om) - Pi(th0, om))
        err = abs(lhs - rhs)
        check(err < mp.mpf(10) ** -40, "ω %s, x %s, θ0 %s: |integral - closed form| = %s"
              % (mp.nstr(om, 3), mp.nstr(x, 4), mp.nstr(th0, 4), mp.nstr(err, 3)))

print("2. continuation to x = √n ξ against Y_in κ^±")
mp.mp.dps = 60
worst = 0
for n in (mp.mpf("57.5"), mp.mpf("203.25"), mp.mpf("1001.5")):
    for s in (1, -1):                                           # +1: upper half plane, -1: lower
        for (mu, om) in ((-3, mp.mpf("3.82")), (-1, mp.mpf("1.3")), (0, mp.mpf("3.82")), (1, mp.mpf("3.82")),
                         (3, mp.mpf("1.3")), (3, mp.mpf("3.82")), (1, mp.mpf("1.3")), (-1, mp.mpf("3.82"))):
            c = A2 - 1 - 1j * mu * om
            rmin = max(mp.sqrt(max(2, 1.5 * abs(c)) / n), n ** mp.mpf(-0.25)) * mp.mpf("1.02")
            rho = mp.mpf(rng.uniform(float(rmin), 1.0))
            phi = mp.mpf(rng.uniform(0.05, 1.52)) * s
            xi = rho * mp.expj(phi)
            th = mp.mpf(rng.uniform(0, 6.3))
            X = mp.sqrt(n) * xi
            h = max(abs(X.imag), mp.mpf("0.5")) * s
            pts = [mp.mpf("0.5"), mp.mpc(0.5, h), mp.mpc(X.real, h), X]
            segs = [(a, b) for a, b in zip(pts, pts[1:]) if abs(b - a) > mp.mpf(10) ** -30]
            # Φ and L = ln(1 - x²) at X by quadrature of their derivatives along the path
            Phi = mp.log(mp.mpf("0.5")) - mp.log(mp.mpf("0.75")) / 2
            L = mp.log(mp.mpf("0.75"))
            Ls = []
            for a, b in segs:
                Ls.append(L)
                Phi += segquad(lambda t: 1 / t + t / (1 - t ** 2), a, b)
                L += segquad(lambda t: -2 * t / (1 - t ** 2), a, b)
            # the segment formula for L agrees with the quadratures at every segment's end
            ok_L = all(abs(La + mp.log((1 - b) / (1 - a)) + mp.log((1 + b) / (1 + a)) - Le) < mp.mpf(10) ** -40
                       for (a, b), La, Le in zip(segs, Ls, Ls[1:] + [L]))
            th0 = th - om * L
            itg = mp.quad(lambda t: 2 * t * F(th0 + om * mp.log(1 - t ** 2)) ** 2 / (1 - t ** 2), [0, mp.mpf("0.5")])
            for (a, b), La in zip(segs, Ls):
                itg += segquad(lambda t, a=a, La=La: 2 * t * F(th0 + om * (La + mp.log((1 - t) / (1 - a))
                                                                          + mp.log((1 + t) / (1 + a)))) ** 2
                               / (1 - t ** 2), a, b)
            logA = 1j * mu * th0 + Pi(th0, om) + mp.log(X / (1 - X)) - itg
            Bq = (1 - X) / (1 + X)
            log_dy = -n * Phi + logA + mp.log(1 - Bq)
            log_ds = mp.log(mp.sqrt(n)) - n * Phi + logA + mp.log(1 + Bq)
            z = xi ** 2
            log_in = -1 / (2 * z) + A2 * mp.log(z) + Pi(th, om) + 1j * mu * (th - 2 * om * mp.log(xi))
            ks = {"stokes": 0, "": s}.get(MUT, s)
            log_k = (mp.log(-2) - (0 if MUT == "half" else s) * 1j * n * mp.pi / 2
                     - (-s if MUT == "grav" else s) * 1j * mp.pi * A2
                     + (A2 - (-1 if MUT == "nexp" else 1) * 1j * mu * om) * mp.log(n) - ks * mp.pi * mu * om)
            ry = mp.exp(log_dy - log_in - log_k) - 1
            rs = mp.exp(log_ds - log_in - log_k - mp.log(mp.power(z, mp.mpf(-0.5)))) - 1
            r4 = n * rho ** 4
            hyp = n * rho ** 2 >= 2 and r4 >= 1 and 3 * abs(c) <= 2 * n * rho ** 2 and rho <= 1
            bound = 1 / r4 + 3 * abs(c) / (n * rho ** 2) * (1 + 1 / r4)
            q = max(abs(ry), abs(rs)) / bound
            worst = max(worst, q)
            check(ok_L and hyp and q <= 1,
                  "n %s, %s, μ %d, ω %s, |ξ| %s, arg ξ %s: |r_y| %s, |r_σ| %s, bound %s (ratio %s)%s"
                  % (mp.nstr(n, 6), "upper" if s > 0 else "lower", mu, mp.nstr(om, 3), mp.nstr(rho, 3),
                     mp.nstr(phi, 3), mp.nstr(abs(ry), 3), mp.nstr(abs(rs), 3), mp.nstr(bound, 3), mp.nstr(q, 3),
                     "" if ok_L else " [segment L disagrees]"))
print("largest |r| / bound: %s" % mp.nstr(worst, 4))

print("3. witnesses of review/MustFail1135z.lean")
exec(open(__file__.replace("check_kappa.py", "witnesses_kappa.py"), encoding="utf-8").read())

print("4. |ξ| > 1 (numerical evidence)")
exec(open(__file__.replace("check_kappa.py", "large_xi_kappa.py"), encoding="utf-8").read())
print("mutation: %s" % (MUT or "none"))
print("%d failures" % len(fails))
sys.exit(1 if fails else 0)
