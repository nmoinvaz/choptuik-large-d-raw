"""Independent shooting check of the d = 3 wave-map profiles f0 and f1 against wavemap_f1_enclose.py's interval.

Equation (from the d-dimensional self-similar wave map, d = 3): (1 - r^2) f'' + (2/r - 2r) f' - sin(2f)/r^2 = 0, i.e.
(1 - r^2)(r^2 f')' = sin 2f. My own series at r = 0 (f odd, f'(0) = a) and at x = 1 - r (f = pi/2 + phi, f'(1) = b),
mpmath's Taylor ODE solver (odefun) from r = 0.04 to 0.5, and Newton on (a, b) for the mismatch at r = 0.5. Shares nothing
with the certificate but the equation.

    python3 indep_f1.py [--profile f0|f1] [--mutate=mid]   (mid: sin 2f x 1.01 in the middle integration only)
Exit 0 when f1's a lies in the certificate's interval (or f0's a = 2, b = 1 to 1e-40), else 1.
"""
import sys
import mpmath as mp

mp.mp.dps = 60
MUT = 1.01 if "--mutate=mid" in sys.argv else 1
PROFILE = "f0" if "--profile" in sys.argv and sys.argv[sys.argv.index("--profile") + 1] == "f0" else "f1"
RA, RM = mp.mpf("0.04"), mp.mpf("0.5")
LO = mp.mpf("21.7574141818783788336972776548941469786138")
HI = mp.mpf("21.7574141818783788336972776548941469903648")
STORED = mp.mpf("21.7574141818783788336972776548941469847187253609746240060252904358962004029")  # raw AC25-sprite2, 80 digits


def sincos_series(u, n):
    """Coefficients of sin u and cos u for a series u with u_0 = 0, from s' = c u', c' = -s u'."""
    s, c = [mp.mpf(0)] * n, [mp.mpf(0)] * n
    c[0] = mp.mpf(1)
    for k in range(1, n):
        s[k] = mp.fsum(j * u[j] * c[k - j] for j in range(1, k + 1)) / k
        c[k] = -mp.fsum(j * u[j] * s[k - j] for j in range(1, k + 1)) / k
    return s, c


def left(a, n=300):
    """f = sum f_k r^k: k(k+1) f_k - (k-1)(k-2) f_{k-2} = [sin 2f]_k, with [sin 2f]_k = 2 f_k + (lower terms)."""
    f = [mp.mpf(0)] * n
    f[1] = a
    s, c = [mp.mpf(0)] * n, [mp.mpf(0)] * n
    c[0] = mp.mpf(1)
    u = [mp.mpf(0)] * n
    u[1] = 2 * a
    s[1], c[1] = u[1], mp.mpf(0)
    for k in range(2, n):
        rest = mp.fsum(j * u[j] * c[k - j] for j in range(1, k)) / k
        f[k] = ((k - 1) * (k - 2) * f[k - 2] + rest) / ((k + 2) * (k - 1))
        u[k] = 2 * f[k]
        s[k] = u[k] + rest
        c[k] = -mp.fsum(j * u[j] * s[k - j] for j in range(1, k + 1)) / k
    return f


def right(b, n=260):
    """phi = sum p_k x^k, x = 1 - r: x(2 - x) g' = -sin 2phi, g = (1 - x)^2 phi'; p_1 = -b."""
    p = [mp.mpf(0)] * (n + 1)
    p[1] = -b
    u = [mp.mpf(0)] * (n + 1)
    u[1] = 2 * p[1]
    s, c = [mp.mpf(0)] * (n + 1), [mp.mpf(0)] * (n + 1)
    c[0] = mp.mpf(1)
    s[1] = u[1]
    g = lambda k: (k + 1) * p[k + 1] - 2 * k * p[k] + ((k - 1) * p[k - 1] if k >= 1 else 0)  # noqa: E731
    for k in range(1, n):
        # 2k g_k - (k-1) g_{k-1} = -S_k, with g_k = (k+1) p_{k+1} - 2k p_k + (k-1) p_{k-1}
        known = 2 * k * (-2 * k * p[k] + (k - 1) * p[k - 1]) - (k - 1) * g(k - 1)
        p[k + 1] = (-s[k] - known) / (2 * k * (k + 1))
        u[k + 1] = 2 * p[k + 1]
        k1 = k + 1
        s[k1] = mp.fsum(j * u[j] * c[k1 - j] for j in range(1, k1 + 1)) / k1
        c[k1] = -mp.fsum(j * u[j] * s[k1 - j] for j in range(1, k1 + 1)) / k1
    return p


def ev(coef, x):
    return mp.polyval(coef[::-1], x), mp.polyval([k * coef[k] for k in range(len(coef) - 1, 0, -1)], x)


def mismatch(a, b):
    f, fp = ev(left(a), RA)
    sol = mp.odefun(lambda r, y: [y[1], (MUT * mp.sin(2 * y[0]) / (1 - r * r) - 2 * r * y[1]) / (r * r)], RA, [f, fp])
    fm, fpm = sol(RM)
    ph, php = ev(right(b), 1 - RM)
    return [fm - (mp.pi / 2 + ph), fpm - (-php)]


def main():
    # Series self-checks: 2 arctan r at both ends (f0: a = 2, b = 1)
    fl = left(mp.mpf(2), 40)
    tl = mp.taylor(lambda r: 2 * mp.atan(r), 0, 39)
    pr = right(mp.mpf(1), 40)
    tr = mp.taylor(lambda x: 2 * mp.atan(1 - x) - mp.pi / 2, 0, 40)
    e1 = max(abs(fl[k] - tl[k]) for k in range(40))
    e2 = max(abs(pr[k] - tr[k]) for k in range(40))
    print(f"series vs 2 atan r: centre {mp.nstr(e1, 3)}, cone {mp.nstr(e2, 3)}")
    if e1 > 1e-50 or e2 > 1e-50:
        print("FAIL series self-check"); return 1
    start = (mp.mpf("2.1"), mp.mpf("0.9")) if PROFILE == "f0" else \
        (mp.mpf("21.757414181878378833697277654894"), mp.mpf("-0.305664411406801704432259612604"))  # csv, 30 digits
    a, b = mp.findroot(lambda a, b: mismatch(a, b), start, tol=mp.mpf(10) ** -100, maxsteps=12)
    res = mismatch(a, b)
    print(f"profile {PROFILE} mutate {MUT}: a = {mp.nstr(a, 50)}\n  b = {mp.nstr(b, 50)}\n"
          f"  residual {mp.nstr(max(abs(r) for r in res), 3)}")
    if PROFILE == "f0":
        ok = abs(a - 2) < 1e-40 and abs(b - 1) < 1e-40
        print(f"f0: |a - 2| = {mp.nstr(abs(a - 2), 3)}, |b - 1| = {mp.nstr(abs(b - 1), 3)}: {'ok' if ok else 'FAIL'}")
        return 0 if ok else 1
    inside = LO <= a <= HI
    print(f"a - stored (80 digits) = {mp.nstr(a - STORED, 3)}; certificate interval width {mp.nstr(HI - LO, 3)}; "
          f"a inside: {inside}")
    return 0 if inside else 1


if __name__ == "__main__":
    sys.exit(main())
