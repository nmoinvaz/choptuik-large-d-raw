#!/usr/bin/env python3
"""#1153 probe 2: the valley segment integrated in a tilted radial variable, in double precision, on a converged state.

    python3 p2_tilt_segment.py STATE.npz OUT.json [--A=1.45e-3] [--kappa=5.5] [--rtol=1e-12] [--max_fev=400000]
                               [--mutate=none|nochart]

hp marches in x. The p equation, x (x - c) p_x = -omega x p_th + G p - c p + (n/2) c (p + m), turns stiff like
1/(c - x) in the valley near x 0.0143 and singular where c = x (notes/LOW_D.md 17). Here the segment of the valley
(the plan's densest, nodes x_a -> x_b) is integrated in xi, with x = xi + h(theta) beta(xi):
beta = 16 s^2 (1 - s)^2, s = (xi - x_a)/(x_b - x_a), so x = xi and x_xi = 1 at both nodes; h has period pi (as c),
h' = A (phi - <phi>), phi = exp(kappa (cos 2(theta - theta_v) - 1)), theta_v the valley's grid angle at the start.
With x_xi = 1 + h beta' and x_th = h' beta, every field u obeys u_x = u_xi / x_xi and u_th|x = u_th|xi - x_th u_x:
    c_xi = x_xi G / x,  a_xi = x_xi H / (2x),
    p_xi = x_xi (-omega x p_th + G p - c p + (n/2) c (p + m)) / (x (x - c - omega x_th)),
    m_xi = x_xi (-omega x m_th - G m + c m - (n/2) c (p + m)) / (x (x + c - omega x_th)),
G = (n-1)(c a^2 - c), H = a (p^2 + m^2) + (n-1)(a - a^3), n = D - 2, omega = 2 pi / Delta (hp/src/model.rs). The
fields live on the full grid of 2M points theta_j = pi j / M (the stored half grid, with p, m odd and a, c even under
theta -> theta + pi), d/dtheta by FFT. scipy's DOP853 at --rtol (atol 1e-3 rtol). Recorded: accepted steps, right-hand
side evaluations, the smallest (c - x + omega x_th) on the accepted steps (the p coefficient's margin; the tilt must
keep it positive),
and at x_b the largest difference from the state's next node, relative to each field's largest value.
Pass: the end difference below 1e-6. Controls, which must not pass: --mutate=nochart drops omega x_th from both
transport coefficients (the chart's own term); --A=0 is the march in x itself, stopped after --max_fev evaluations
(its steps shrink with c - x) and recorded with the xi it reached; above the closing it is a baseline of steps, not a
control that must fail, since the march in x is valid there. Exit 0 on a pass, 1 otherwise.
"""
import json
import sys
import time

import numpy as np
from scipy.integrate import solve_ivp

from hpkernel.driver import load


def opt(name, default):
    return next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{name}=")), default)


state, out = sys.argv[1], sys.argv[2]
A, kappa = float(opt("A", "1.45e-3")), float(opt("kappa", "5.5"))
rtol, max_fev, mutate = float(opt("rtol", "1e-12")), int(opt("max_fev", "400000")), opt("mutate", "none")
zh, zl, meta = load(state)
z = np.asarray(zh) + np.asarray(zl)
M, nodes, D = meta["M"], list(meta["nodes"]), meta["D"]
segs = meta["segs"]
b = max(range(len(nodes) - 1), key=lambda i: len(segs[i]))
xa, xb = nodes[b], nodes[b + 1]
n, Delta = D - 2.0, float(z[-1])
omega = 2 * np.pi / Delta
N = 2 * M
th = np.pi * np.arange(N) / M
k = np.fft.fftfreq(N, d=1.0 / N)
k[N // 2] = 0.0


def dth(f):
    return np.real(np.fft.ifft(1j * k * np.fft.fft(f)))


def node(i):
    o = 2 * M + 4 * M * i
    p, m_, a, c = z[o:o + 4 * M].reshape(4, M)
    return np.concatenate([p, -p]), np.concatenate([m_, -m_]), np.concatenate([a, a]), np.concatenate([c, c])


p0, m0, a0, c0 = node(b)
iv = int(np.argmin(c0[:M] - xa))  # the valley's angle at the start node
p1, m1, a1, c1 = node(b + 1)
iv1 = int(np.argmin(c1[:M] - xb))
thv = th[iv]
phi = np.exp(kappa * (np.cos(2 * (th - thv)) - 1))
hp_ = A * (phi - phi.mean())
hk = np.fft.fft(hp_)
with np.errstate(divide="ignore", invalid="ignore"):
    h = np.real(np.fft.ifft(np.where(k != 0, hk / (1j * k), 0.0)))
L = xb - xa
fev = [0]
margin = [np.inf]
xi_last = [xa]


class Capped(Exception):
    pass


def rhs(xi, y):
    fev[0] += 1
    if fev[0] > max_fev:
        raise Capped
    xi_last[0] = xi
    p, m_, a, c = y.reshape(4, N)
    s = (xi - xa) / L
    beta, dbeta = 16 * s * s * (1 - s) ** 2, 32 * s * (1 - s) * (1 - 2 * s) / L
    x = xi + h * beta
    xxi, xth = 1 + h * dbeta, hp_ * beta
    G = (n - 1) * (c * a * a - c)
    H = a * (p * p + m_ * m_) + (n - 1) * (a - a ** 3)
    chart = 0.0 if mutate == "nochart" else omega * xth
    cp, cm = x - c - chart, x + c - chart
    dp = xxi * (-omega * x * dth(p) + G * p - c * p + 0.5 * n * c * (p + m_)) / (x * cp)
    dm = xxi * (-omega * x * dth(m_) - G * m_ + c * m_ - 0.5 * n * c * (p + m_)) / (x * cm)
    return np.concatenate([dp, dm, xxi * H / (2 * x), xxi * G / x])


y0 = np.concatenate([p0, m0, a0, c0])
t0 = time.time()
rec = dict(state=state.split("/")[-1], D=D, M=M, segment=[xa, xb], plan_steps_in_segment=len(segs[b]) - 1, A=A,
           kappa=kappa, theta_v=float(thv), valley_index_start=iv, valley_index_end=iv1, rtol=rtol, mutate=mutate,
           max_fev=max_fev, h_max=float(np.abs(h).max()), omega_hprime_max=float(omega * hp_.max()),
           omega_hprime_min=float(omega * hp_.min()))
try:
    sol = solve_ivp(rhs, (xa, xb), y0, method="DOP853", rtol=rtol, atol=1e-3 * rtol, dense_output=False)
    yb = sol.y[:, -1]
    for xi, y in zip(sol.t, sol.y.T):  # the p coefficient's margin c - x + omega x_th on the accepted steps
        s_ = (xi - xa) / L
        beta = 16 * s_ * s_ * (1 - s_) ** 2
        chart = 0.0 if mutate == "nochart" else omega * hp_ * beta
        margin[0] = min(margin[0], float(np.min(y[3 * N:] - (xi + h * beta) + chart)))
    rel = {}
    for name_, got, want in zip("pmac", yb.reshape(4, N), (p1, m1, a1, c1)):
        rel[name_] = float(np.abs(got - want).max() / np.abs(want).max())
    worst = max(rel.values()) if np.all(np.isfinite(yb)) else float("inf")
    rec.update(status=sol.status, message=sol.message, steps=int(len(sol.t) - 1), fev=fev[0], xi_end=float(sol.t[-1]),
               end_rel=rel, end_rel_max=worst, passed=bool(sol.status == 0 and worst < 1e-6))
except Capped:
    rec.update(status="capped", steps=None, fev=fev[0], xi_end=float(xi_last[0]), end_rel_max=None, passed=False)
rec.update(margin_min=float(margin[0]), wall_s=round(time.time() - t0, 1))
json.dump(rec, open(out, "w"), indent=1)
print(json.dumps(rec), flush=True)
sys.exit(0 if rec["passed"] else 1)
