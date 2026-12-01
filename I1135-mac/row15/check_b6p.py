"""Independent check of FORMAL.md row 15, Lemma B6' of proof/C_selection.md section 12 (LemmaB6P.lean).

(A) The phase, in sympy: t Phi'(1 - t) = 1/((1 - t)(2 - t)) = l; psi' = l/t and psi' = -d/dt Phi(1 - t); psi(1/2) =
    -Phi(1/2); l/t = 1/(2t) + 1/(1 - t) - 1/(2(2 - t)); 2l - 1 = t(3 - t)/((1 - t)(2 - t)), so l >= 1/2 on [0, 1);
    (s^(k+1) e^(n psi))' = e^(n psi) s^k (n l + k + 1); and e^(n psi) = (t(2 - t))^(n/2)/(1 - t)^n at random points
    (mpmath, 50 digits).
(B) The Laplace bound by quadrature: int_0^t e^(n psi(s)) s^k ds <= e^(n psi(t)) t^(k+1)/(n/2 + k + 1) on a grid of
    n, k and t, and the ratio is above 0.99 at t = 1e-4, where n t is small (the rate n/2 is sharp there).
(C) The transport cancels: V = R^3, a random matrix T, U(t) = t^T = expm(T ln t), E = e^(n psi), w a random
    polynomial vector; t a' - (n l + T) a - t E U w' = 0 at random t (mpmath, 40 digits).
(D) The scalar model w = c + r, u = e^(-n psi) v: u' = -(n l/t) u + QR w, w' = u, from w(0) = c = 1 (r(0) = 0).
    For every QR and n of the grid, sup |r| <= e^(k0 t0^2/(n/2 + 1)) - 1 (`remainder_bound`, k = 0, k0 = |QR|) and,
    for n >= 1, sup |r| <= C/n with C = 2 k0 t0^2 e^(2 k0 t0^2) (`lemmaB6P_remainder`).
(E) The same model with r(t0) = 0, as step 4 has it: r = W/W(t0) - 1 with W the solution from w(0) = 1.
    (E1) at QR = -20 and n = 1, W(t0) is near 0 and sup |r| breaks (D)'s bound; W(t0) changes sign on n in [1, 2]
    and at n = 1 on QR in [-30, -5], so at those roots no solution with r(t0) = 0 exists; (E1b) at n = 1 and QR
    1e-7 above that root, sup |r| exceeds step 4's bound with C2 = 2|QR| (1/(n l) <= 2/n); (E2) every grid case
    with K t0 < 1, K = k0 t0/(n/2 + 1), meets `sup_bound_end`'s sup |r| <= K t0/(1 - K t0); (E3) r = 7 - 28 t^2
    meets `control_backward`'s bound on r' on a grid of tau, and r(1/10) = 6.72 > e^(7/4) - 1.

--mutate=phase (psi with +ln(1 - t)), rate (n in place of n/2 in (B)), transport (E' = n l E in (C)), backpin (the
r(t0) = 0 solution in (D)), pin (w(0) = 1.1 in (D)), nores (QR = -2 in (E1)): each must fail.
"""
import argparse
import random
import sys

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

ap = argparse.ArgumentParser()
ap.add_argument("--mutate", default="", choices=["", "phase", "rate", "transport", "backpin", "pin", "nores"])
mut = ap.parse_args().mutate
fails = []


def report(tag, ok, text):
    print(f"({tag}) {text}: {'OK' if ok else 'BAD'}")
    if not ok:
        fails.append(tag)


# (A) the phase
t, x, n, k, s = sp.symbols('t x n k s', positive=True)
Phi = sp.log(x) - sp.log(1 - x**2)/2
ell = 1/((1 - t)*(2 - t))
sg = 1 if mut == "phase" else -1
psi = sp.log(t)/2 + sg*sp.log(1 - t) + sp.log(2 - t)/2
dPhi = sp.diff(Phi, x)
report("A1", sp.simplify(dPhi - 1/(x*(1 - x**2))) == 0 and sp.simplify(t*dPhi.subs(x, 1 - t) - ell) == 0,
       "Phi' = 1/(x(1 - x^2)) and t Phi'(1 - t) = l")
dpsi = sp.diff(psi, t)
report("A2", sp.simplify(dpsi - ell/t) == 0 and sp.simplify(dpsi + sp.diff(Phi.subs(x, 1 - t), t)) == 0,
       "psi' = l/t = -d/dt Phi(1 - t)")
half = sp.Rational(1, 2)
report("A3", abs(sp.N(psi.subs(t, half) + Phi.subs(x, 1 - half), 50)) < 1e-45, "psi(1/2) = -Phi(1/2)")
report("A4", sp.simplify(ell/t - (1/(2*t) + 1/(1 - t) - 1/(2*(2 - t)))) == 0
       and sp.simplify(2*ell - 1 - t*(3 - t)/((1 - t)*(2 - t))) == 0,
       "l/t partial fractions and 2l - 1 = t(3 - t)/((1 - t)(2 - t))")
ell_s, psi_s = ell.subs(t, s), psi.subs(t, s)
g = s**(k + 1)*sp.exp(n*psi_s)
report("A5", sp.simplify(sp.diff(g, s) - sp.exp(n*psi_s)*s**k*(n*ell_s + k + 1)) == 0,
       "(s^(k+1) e^(n psi))' = e^(n psi) s^k (n l + k + 1)")
mp.mp.dps = 50
rnd = random.Random(1135)
worst = mp.mpf(0)
for _ in range(8):
    tv, nv = mp.mpf(rnd.uniform(0.01, 0.99)), mp.mpf(rnd.uniform(0, 30))
    lhs = mp.exp(nv*sp.lambdify(t, psi, "mpmath")(tv))
    worst = max(worst, abs(lhs/((tv*(2 - tv))**(nv/2)/(1 - tv)**nv) - 1))
report("A6", worst < mp.mpf(10)**-40, f"e^(n psi) = (t(2 - t))^(n/2)/(1 - t)^n at 8 random points, max rel "
       f"{mp.nstr(worst, 3)}")

# (B) the Laplace bound
mp.mp.dps = 30
psiN = lambda u: mp.log(u)/2 - mp.log(1 - u) + mp.log(2 - u)/2
worstB, sharp, nB = mp.mpf(-1), mp.mpf(2), 0
for nv in (0, 0.5, 1, 2, 5, 20, 100):
    for kv in sorted({-nv/2, 0, 1, 3}):
        for tv in (1e-4, 0.01, 0.05, 0.25, 0.5, 0.9):
            nv_, kv_, tv_ = mp.mpf(nv), mp.mpf(kv), mp.mpf(tv)
            I = mp.quad(lambda u: mp.exp(nv_*psiN(u))*u**kv_, [0, tv_/2, tv_])
            den = nv_ + kv_ + 1 if mut == "rate" else nv_/2 + kv_ + 1
            B = mp.exp(nv_*psiN(tv_))*tv_**(kv_ + 1)/den
            worstB = max(worstB, I/B)
            nB += 1
            if tv == 1e-4 and nv > 0:
                sharp = min(sharp, I/B)
report("B", worstB <= 1 + mp.mpf(10)**-20, f"int_0^t e^(n psi) s^k <= bound on {nB} grid points, max ratio "
       f"{mp.nstr(worstB, 8)}")
report("B'", sharp > 0.99, f"min ratio at t = 1e-4, n > 0: {mp.nstr(sharp, 6)}")

# (C) the transport
mp.mp.dps = 40
Tm = mp.matrix([[mp.mpf(rnd.uniform(-1, 1)) for _ in range(3)] for _ in range(3)])
nC = mp.mpf('3.7')
coef = [[mp.mpf(rnd.uniform(-1, 1)) for _ in range(4)] for _ in range(3)]
wv = lambda u: mp.matrix([sum(c*u**j for j, c in enumerate(row)) for row in coef])
dwv = lambda u: mp.matrix([sum(j*c*u**(j - 1) for j, c in enumerate(row) if j) for row in coef])
Uf = lambda u: mp.expm(Tm*mp.log(u))
ellN = lambda u: 1/((1 - u)*(2 - u))
if mut == "transport":
    Ef = lambda u: mp.exp(nC*mp.quad(ellN, [mp.mpf('0.5'), u]))
else:
    Ef = lambda u: mp.exp(nC*psiN(u))
af = lambda u: Ef(u)*(Uf(u)*wv(u))
worstC = mp.mpf(0)
for _ in range(4):
    tv = mp.mpf(rnd.uniform(0.05, 0.9))
    da = mp.matrix([mp.diff(lambda u: af(u)[i], tv) for i in range(3)])
    res = tv*da - (nC*ellN(tv)*af(tv) + Tm*af(tv)) - tv*Ef(tv)*(Uf(tv)*dwv(tv))
    worstC = max(worstC, mp.norm(res)/mp.norm(af(tv)))
report("C", worstC < mp.mpf(10)**-25, f"t a' - (n l + T) a - t E U w' = 0 at 4 random t, max rel {mp.nstr(worstC, 3)}")

# (D), (E) the scalar model
t0 = 0.5
ellf = lambda u: 1/((1 - u)*(2 - u))


def model(nv, QR, w0=1.0, ts=1e-7):
    u0 = QR*w0*ts/(nv/2 + 1)
    y0 = [u0, w0 + QR*w0*ts**2/(2*(nv/2 + 1))]
    f = lambda u, y: [-(nv*ellf(u)/u)*y[0] + QR*y[1], y[0]]
    sol = solve_ivp(f, [ts, t0], y0, method='LSODA', rtol=1e-11, atol=1e-14, dense_output=True)
    tt = np.linspace(ts, t0, 4001)
    return tt, sol.sol(tt)[1]


badD, badE2, nE2, e1hit = [], [], 0, False
for QR in (-200, -100, -60, -20, 20, 100):
    k0 = abs(QR)
    for nv in (0, 1, 2, 5, 10, 20, 50, 200):
        tt, W = model(nv, QR, w0=1.1 if mut == "pin" else 1.0)
        rf = W - 1
        rb = W/W[-1] - 1
        r = rb if mut == "backpin" else rf
        sup = np.max(np.abs(r))
        bnd = np.exp(k0*t0**2/(nv/2 + 1)) - 1
        okD = sup <= bnd*(1 + 1e-6)
        if nv >= 1:
            okD = okD and sup <= 2*k0*t0**2*np.exp(2*k0*t0**2)/nv
        if not okD:
            badD.append((QR, nv, float(sup), float(bnd)))
        if QR == -20 and nv == 1:
            e1hit = np.max(np.abs(rb)) > bnd
            e1val = (W[-1], np.max(np.abs(rb)), bnd)
        K = k0*t0/(nv/2 + 1)
        if K*t0 < 1:
            nE2 += 1
            if np.max(np.abs(rb)) > K*t0/(1 - K*t0)*(1 + 1e-6):
                badE2.append((QR, nv))
report("D", not badD, f"r(0) = 0: sup |r| within both bounds on 48 cases; outside: {badD[:3]}")
QRe = -2 if mut == "nores" else -20
Wn = lambda nv, q: model(nv, q)[1][-1]
signs_n = [np.sign(Wn(nv, QRe)) for nv in np.linspace(1, 2, 21)]
signs_q = [np.sign(Wn(1, q)) for q in np.linspace(-30, -5, 26)]
nroot = None
if len(set(signs_n)) > 1:
    a, b = 1.0, 2.0
    for nv in np.linspace(1, 2, 21):
        if np.sign(Wn(nv, QRe)) == signs_n[0]:
            a = nv
        else:
            b = nv
            break
    for _ in range(40):
        m = (a + b)/2
        if np.sign(Wn(m, QRe)) == signs_n[0]:
            a = m
        else:
            b = m
    nroot = (a + b)/2
qroot = None
if len(set(signs_q)) > 1:
    qs = np.linspace(-30, -5, 26)
    i = next(j for j in range(1, 26) if signs_q[j] != signs_q[j - 1])
    a, b = qs[i - 1], qs[i]
    for _ in range(40):
        m = (a + b)/2
        if np.sign(Wn(1, m)) == signs_q[i - 1]:
            a = m
        else:
            b = m
    qroot = (a + b)/2
okE1 = (mut == "nores" or e1hit) and nroot is not None and qroot is not None
report("E1", okE1, f"r(t0) = 0 at QR = {QRe}: W(t0) at n = 1 is {e1val[0]:.4e}, sup |r| {e1val[1]:.4e} > bound "
       f"{e1val[2]:.4e}; W(t0) = 0 at n = {nroot}, and at n = 1 at QR = {qroot}")
okE1b, supb = False, float('nan')
if qroot is not None:
    q1 = qroot + 1e-7
    W1 = model(1, q1)[1]
    supb = float(np.max(np.abs(W1/W1[-1] - 1)))
    okE1b = supb > np.exp(2*abs(q1)*t0**2) - 1
report("E1b", okE1b, f"at n = 1, QR = root + 1e-7: sup |r| with r(t0) = 0 is {supb:.4e} > e^(2|QR| t0^2) - 1 = "
       f"{np.exp(2*abs(qroot)*t0**2) - 1 if qroot else float('nan'):.4e} (step 4's bound with C2 = 2|QR|)")
report("E2", not badE2 and nE2 > 0, f"r(t0) = 0: sup |r| <= K t0/(1 - K t0) on all {nE2} cases with K t0 < 1; "
       f"outside: {badE2}")
taus = np.linspace(1e-4, 0.5 - 1e-4, 2000)
rE = lambda u: 7 - 28*u**2
okH = all(abs(-56*tau) <= 7*tau*(1 + np.max(np.abs(rE(np.linspace(1e-9, tau, 200))))) + 1e-12 for tau in taus)
report("E3", okH and rE(0.1) > np.exp(7/4) - 1 and rE(0.5) == 0,
       f"r = 7 - 28t^2: r(1/2) = 0, meets the bound on r' at 2000 tau, r(1/10) = {rE(0.1):.4f} > e^(7/4) - 1 = "
       f"{np.exp(7/4) - 1:.4f}")

print("FAIL " + ", ".join(fails) if fails else "PASS")
sys.exit(1 if fails else 0)
