"""Independent check of the heat form of the inner problem (GAMMA.md section 3) with mpmath at 50 digits.

It takes concrete fields y, sigma, c of (xi, theta) with random coefficients, forms Y = y/sqrt(s), S = sigma/(sqrt2 s),
C = c composed with xi = sqrt(2s)/(-t), theta = -omega ln(-t), and differentiates both sides numerically
(mp.diff), so no chain rule is used. It shares only the residuals' and the map's definitions with
lean/DSS/HeatForm.lean.

1. At 300 random (s, t, omega): E1 = sqrt2 s A1, E2 = 2 s sqrt(s) A2, E3 = 2 s A3, where
   E1 = L y - c sigma, E2 = L sigma - c xi y_xi - c (y^2/2 - 1) y, E3 = xi c_xi - c y^2/2, L = xi^2 d_xi + omega xi d_th,
   A1 = Y_t - C S, A2 = S_t - C (Y_s + Y^3/4), A3 = C_s - C Y^2/4.
2. The inverse map: s = (xi e^(-theta/omega))^2/2, t = -e^(-theta/omega) undoes (s, t) -> (xi, theta) both ways.
heat_eq is not checked here: once S = Y_t/C near t it is algebra.

--mutate=theta uses theta = +omega ln(-t) (must fail), --mutate=sigma uses S = sigma/s (must fail), --mutate=cubic
uses Y^3/2 in A2 (must fail). Exit 0 when every check passes, 1 otherwise.
"""
import argparse
import random
import sys

import mpmath as mp

mp.mp.dps = 50
ap = argparse.ArgumentParser()
ap.add_argument("--mutate", default="", choices=["", "theta", "sigma", "cubic"])
a = ap.parse_args()
rng = random.Random(1135)
fails = []
TOL = mp.mpf("1e-30")


def rnd(lo=-1.0, hi=1.0):
    return mp.mpf(rng.uniform(lo, hi))


def field(k):
    b = [rnd() for _ in range(6)]
    def f(x, th):
        return (b[0] + b[1] * x * mp.cos(th) + b[2] * x**2 * mp.sin(2 * th + b[3])
                + b[4] * mp.exp(-x) * mp.cos(th + k) + b[5] * x**3 * mp.sin(th))
    return f


y0, sg0, c0 = field(1), field(2), field(3)


def c_f(x, th):
    return 1 + c0(x, th) / 4


def xi(s, t):
    return mp.sqrt(2 * s) / (-t)


def th(om, t):
    return (1 if a.mutate == "theta" else -1) * om * mp.log(-t)


def residuals(om, s, t):
    Y = lambda s_, t_: y0(xi(s_, t_), th(om, t_)) / mp.sqrt(s_)
    if a.mutate == "sigma":
        S = lambda s_, t_: sg0(xi(s_, t_), th(om, t_)) / s_
    else:
        S = lambda s_, t_: sg0(xi(s_, t_), th(om, t_)) / (mp.sqrt(2) * s_)
    C = lambda s_, t_: c_f(xi(s_, t_), th(om, t_))
    cub = 2 if a.mutate == "cubic" else 4
    A1 = mp.diff(Y, (s, t), (0, 1)) - C(s, t) * S(s, t)
    A2 = mp.diff(S, (s, t), (0, 1)) - C(s, t) * (mp.diff(Y, (s, t), (1, 0)) + Y(s, t)**3 / cub)
    A3 = mp.diff(C, (s, t), (1, 0)) - C(s, t) * Y(s, t)**2 / 4
    X, T = xi(s, t), th(om, t)
    L = lambda f: X**2 * mp.diff(f, (X, T), (1, 0)) + om * X * mp.diff(f, (X, T), (0, 1))
    yv, sv, cv = y0(X, T), sg0(X, T), c_f(X, T)
    E1 = L(y0) - cv * sv
    E2 = L(sg0) - (cv * (X * mp.diff(y0, (X, T), (1, 0))) + cv * (yv**2 / 2 - 1) * yv)
    E3 = X * mp.diff(c_f, (X, T), (1, 0)) - cv * yv**2 / 2
    return (E1, mp.sqrt(2) * s * A1), (E2, 2 * s * mp.sqrt(s) * A2), (E3, 2 * s * A3)


def rel(u, v):
    return abs(u - v) / (abs(u) + abs(v) + mp.mpf("1e-40"))


# 1. the identities
worst = [mp.mpf(0)] * 3
for _ in range(300):
    s, t = rnd(0.05, 5), rnd(-5, -0.05)
    om = rnd(0.2, 3) * rng.choice([-1, 1])
    for k, (e, h) in enumerate(residuals(om, s, t)):
        worst[k] = max(worst[k], rel(e, h))
print("identities: largest relative |E1 - sqrt2 s A1| %s, |E2 - 2 s sqrt(s) A2| %s, |E3 - 2 s A3| %s"
      % tuple(mp.nstr(w, 3) for w in worst))
if max(worst) > TOL:
    fails.append("identities")

# 2. the inverse map
worst_inv = mp.mpf(0)
for _ in range(300):
    om = rnd(0.2, 3) * rng.choice([-1, 1])
    s, t = rnd(0.05, 5), rnd(-5, -0.05)
    X, T = xi(s, t), -om * mp.log(-t)
    sq, tq = (X * mp.exp(-T / om))**2 / 2, -mp.exp(-T / om)
    x2, th2 = rnd(0.01, 10), rnd(-10, 10)
    s2, t2 = (x2 * mp.exp(-th2 / om))**2 / 2, -mp.exp(-th2 / om)
    worst_inv = max(worst_inv, rel(sq, s), rel(tq, t), rel(xi(s2, t2), x2), rel(-om * mp.log(-t2), th2))
print("inverse map: largest relative error %s" % mp.nstr(worst_inv, 3))
if worst_inv > TOL:
    fails.append("inverse")

print("FAIL: " + ", ".join(fails) if fails else "all checks pass")
sys.exit(1 if fails else 0)
