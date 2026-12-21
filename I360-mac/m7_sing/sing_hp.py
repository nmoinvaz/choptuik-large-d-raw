"""y+'s convergence radius near the positive real u-axis at 256 bits (NOT rigorous): Taylor steps of order L from the
formal series at 262 e^{-3i pi/4}, down the start ray to |u| = rho, along |u| = rho to each arg, then the root test of
the local series (orders L-20..L). Same right-hand side as lemma6b1_estimate_M.root_test (UM.rhs_gen_M)."""
import math
import sys
import time
sys.path.insert(0, ".")
from flint import acb, arb, acb_series, ctx
import fixed_point_M as FPM
import lemma6_usys_M as UM

M, rho = int(sys.argv[1]), float(sys.argv[2])
args = [float(a) for a in sys.argv[3].split(",")]
PREC, L = 256, int(sys.argv[4]) if len(sys.argv) > 4 else 60
ctx.prec = PREC
KAP = UM.KAPPA
xs = FPM.ZEROS[M]
rho0 = 262.0
sa, N, P, Q, C, R = FPM.setup_M([acb(v) for v in xs], M, f"{rho0 ** -0.5:.10f}")
ctx.prec = PREC
E3 = (acb(0, -1) * 3 * arb.pi() / 4).exp()
u = acb(arb(rho0)) * E3
z0 = 1 / u
w = sa.w
y = [P[m](z0) for m in sa.odd] + [Q[m](z0) - (1 + acb(0, 1) * m * w) * P[m](z0) for m in sa.odd]
y += [KAP * (C[n](z0) - (1 if n == 0 else 0)) for n in sa.even]
y = [acb(v.mid()) for v in y]
zero = acb_series([0], prec=L + 1)


def local(c, y):
    ctx.cap = L + 1
    zs = 1 / acb_series([c, 1], prec=L + 1)
    Ys = [acb_series([v], prec=L + 1) for v in y]
    for _ in range(L):
        Fs = UM.rhs_gen_M(M, Ys, zs, w, zero)
        Ys = [acb_series([y[i]], prec=L + 1) + Fs[i].integral() for i in range(len(y))]
    return Ys


def radius(Ys):
    est = []
    for k in range(L - 20, L + 1, 10):
        mk = max(float(abs(s.coeffs()[k]).mid()) if len(s.coeffs()) > k else 0.0 for s in Ys)
        est.append(mk ** (-1.0 / k) if mk > 0 else float("inf"))
    return est


def step_to(c, y, target):
    """Taylor steps from c to target along the chord, each at most a quarter of the local radius"""
    n = 0
    while True:
        Ys = local(c, y)
        r = min(radius(Ys))
        d = target - c
        ad = float(abs(d).mid())
        h = d if ad <= r / 4 else d * (r / 4 / ad)
        y = []
        for s in Ys:
            acc = acb(0)
            for cf in reversed(s.coeffs()):
                acc = acc * h + cf
            y.append(acb(acc.mid()))
        c = c + h
        n += 1
        if ad <= r / 4:
            return c, y, n


t0 = time.time()
c, y, n1 = step_to(u, y, acb(arb(rho)) * E3)
print(f"M = {M}: ray 262 -> {rho}: {n1} steps [{time.time() - t0:.0f} s]", flush=True)
th = -3 * math.pi / 4
for a in sorted(args):
    nsteps = 0
    while th < a - 1e-12:
        th2 = min(a, th + 0.05)
        c, y, n = step_to(c, y, acb(arb(rho)) * acb(0, arb(th2)).exp())
        th, nsteps = th2, nsteps + n
    est = radius(local(c, y))
    big = max(float(abs(v).mid()) for v in y)
    print(f"M = {M} |u| = {rho} arg {a:+.3f}: radius {', '.join(f'{e:.3f}' for e in est)}; max|y| {big:.3g}; "
          f"{nsteps} arc steps [{time.time() - t0:.0f} s]", flush=True)
