#!/usr/bin/env python3
"""Lemma B6′ in full, numerically (#1135, the independent check of DSS/LemmaB6PSolve.lean, FORMAL.md row 15).

The system is the lemma's, with ℓ(t) = 1/((1 − t)(2 − t)) and ψ(t) = (ln t)/2 − ln(1 − t) + ln(2 − t)/2 (ψ′ = ℓ/t):
    t a′ = (nℓ + 𝓣₀ + t𝓣₁) a + t𝓠 v,    v′ = 𝓡 a + 𝓢 v,
with two fast components a ∈ ℂ², two slow ones v ∈ ℂ², 𝓣₀ = X diag(λ₁, λ₂) X⁻¹ for a fixed non-normal X, and
𝓣₁, 𝓠, 𝓡, 𝓢 smooth matrix functions on [0, ½] drawn once from a seeded generator. The base point has
λ = (0.5 + 0.7i, 0.8 − 0.2i), so a = 0.5 and ρ = 0.3, larger than the paper's ρ so that the effect shows.

The lemma says a = e^{nψ}U(k + r), U = t^{𝓣₀}W, with ‖W − I‖ = O(t^(1−ρ)), sup‖r‖ ≤ C‖k‖/n and
‖v‖ ≤ Ce^{nψ}t‖k‖/n, one C for every n ≥ 1. This script integrates the ODEs in u = ln t with scipy's DOP853, for
D = W − I, c = b − k and z = w/t, where b = e^{−nψ}t^{−𝓣₀}a and w = e^{−nψ}v are exact changes of variables:
    dD/du = t K (I + D),   dc/du = t K (k + c) + t² t^{−𝓣₀}𝓠 z,   dz/du = −(nℓ + 1) z + 𝓡 t^{𝓣₀}(k + c) + t𝓢 z,
K = t^{−𝓣₀}𝓣₁t^{𝓣₀}, from t₀ = 1e-30 with D = c = z = 0; then r = W⁻¹b − k = W⁻¹(c − Dk). No Volterra map, no
Bielecki weight and no fixed point are used. What it shares with the Lean code: the statement (the system, ℓ, ψ and
the form of the decomposition), nothing of the proof. mpmath supplies the quadrature of --part=docs.

Parts, each exit 0 iff all its criteria hold; the criteria were fixed before the first run:

  --part=order   P1: W → I, the solution exists: ‖W(t) − I‖ ≤ 1e-9 at t = 1e-20, and W from t₀ = 1e-30 and from
                 1e-40 agree to 1e-9 on t ∈ [1e-20, ½]. P2: ‖W − I‖/t^(1−ρ) has max/min ≤ 1.5 on t ∈ [1e-20, 1e-4].
                 P3 (the finding): ‖W − I‖/t grows by at least 1e4 from t = 1e-4 down to 1e-20, while at the
                 control point λ = (0.5 + 0.7i, 0.5 − 0.2i) (ρ = 0) its max/min is at most 5 there.
                 --mut=rho1 (λ₂ = 1.5 − 0.2i, ρ = 1) must fail P1.
  --part=uniform P4: q_r(n) = n sup_t ‖r‖/‖k‖ and q_v(n) = n sup_t ‖v‖/(e^{nψ}t‖k‖) (max over three k, t on a grid of
                 (0, ½]) for n = 4, 16, 64, 256, 1024 satisfy q(1024)/q(256) ∈ [0.8, 1.25] and q(n) ≤ 1.25 q(1024).
                 Planted: 𝓠 = 0 gives r = 0, sup‖r‖ ≤ 1e-9. Accuracy: q_r and q_v at n = 1024 with rtol 1e-9
                 agree with rtol 1e-11 to 1e-6 (--mut=loose, rtol 1e-4, must fail it). --mut=weight (r read off
                 without e^{−nψ}) and --mut=ell (ψ from ℓ + ½, so ℓ(0) = 1) must fail P4. Every q must be
                 finite for P4 to pass.
  --part=direct  P5: for n = 16, the original (a, v) system integrated in t from 1e-2 to ½, started from the scaled
                 solution, ends within 1e-8 (relative) of it. --mut=bsign (𝓠's sign flipped in dc/du) must fail.
  --part=docs    the counterexamples that the review files' docstrings name (MustFail1135ba–bd), evaluated: each
                 mutated statement is false there, and the true theorem holds there. --mut=input breaks one input of
                 each row (a factor, an exponent, a swap): every row must then fail.

--out=FILE (order, uniform) writes the data of the graphs as CSV.
"""
import sys

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp


def opt(name, default):
    return type(default)(next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{name}=")), default))


PART, MUT, OUT = opt("part", ""), opt("mut", ""), opt("out", "")
T = 0.5
LAM = {"base": (0.5 + 0.7j, 0.8 - 0.2j), "rho0": (0.5 + 0.7j, 0.5 - 0.2j), "rho1": (0.5 + 0.7j, 1.5 - 0.2j)}
X = np.array([[1, 0.6 + 0.2j], [0.3 - 0.1j, 1]])
XI = np.linalg.inv(X)
G = np.random.default_rng(1135)


def cmat():
    return G.standard_normal((2, 2)) + 1j * G.standard_normal((2, 2))


M1, M1B, MQ, MR, MS = (cmat() for _ in range(5))
KS = np.array([[1, 0], [0, 1], [(1 + 1j) / 2, (1 - 1j) / 2]]).T  # columns: the three k


def ell(t):
    return 1 / ((1 - t) * (2 - t))


def T1(t):
    return M1 + t * M1B


def Q(t):
    return MQ * (1 + t)


def R(t):
    return MR * np.cos(t)


def S(t):
    return MS * (1 - t / 2)


def tpow(t, lam, sign):
    return X @ np.diag(np.exp(sign * np.array(lam) * np.log(t))) @ XI


def rhs(u, y, n, lam, qs, bs):
    t = np.exp(u)
    D = y[:4].reshape(2, 2)
    c = y[4:10].reshape(2, 3)
    z = y[10:16].reshape(2, 3)
    tm, tp = tpow(t, lam, -1), tpow(t, lam, 1)
    K = tm @ T1(t) @ tp
    dD = t * K @ (np.eye(2) + D)
    dc = t * K @ (KS + c) + bs * t * t * tm @ (qs * Q(t)) @ z
    dz = -(n * ell(t) + 1) * z + R(t) @ tp @ (KS + c) + t * S(t) @ z
    return np.concatenate([dD.ravel(), dc.ravel(), dz.ravel()])


def solve(n, lam, ts, t0=1e-30, qs=1.0, bs=1.0, rtol=1e-11):
    s = solve_ivp(rhs, (np.log(t0), np.log(ts[-1])), np.zeros(16, complex), method="DOP853", t_eval=np.log(ts),
                  args=(n, lam, qs, bs), rtol=rtol, atol=1e-300)
    assert s.success, s.message
    D = s.y[:4].T.reshape(-1, 2, 2)
    c = s.y[4:10].T.reshape(-1, 2, 3)
    z = s.y[10:16].T.reshape(-1, 2, 3)
    W = np.eye(2) + D
    r = np.linalg.solve(W, c - D @ KS)
    return D, c, z, r


def psi(t):
    return np.log(t) / 2 - np.log(1 - t) + np.log(2 - t) / 2


def report(rows):
    bad = 0
    for name, val, ok in rows:
        print("%-62s %-28s %s" % (name, val, "PASS" if ok else "FAIL"))
        bad += not ok
    return bad


def part_order():
    lam = LAM["rho1" if MUT == "rho1" else "base"]
    rho = lam[1].real - lam[0].real
    ts = np.logspace(-20, np.log10(T), 241)
    D, *_ = solve(4, lam, ts)
    D40, *_ = solve(4, lam, ts, t0=1e-40)
    nD = np.linalg.norm(D, 2, axis=(1, 2))
    dif = np.max(np.linalg.norm(D - D40, 2, axis=(1, 2)))
    lo = ts <= 1e-4
    r1 = nD[lo] / ts[lo] ** (1 - rho)
    rt = nD[lo] / ts[lo]
    D0, *_ = solve(4, LAM["rho0"], ts)
    r0 = np.linalg.norm(D0, 2, axis=(1, 2))[lo] / ts[lo]
    if OUT:
        with open(OUT, "w") as f:
            f.write("t,normWmI,ratio_rho,ratio_t,ratio_t_rho0\n")
            for t, a, b, c, d in zip(ts[lo], nD[lo], r1, rt, r0):
                f.write("%.6e,%.10e,%.10e,%.10e,%.10e\n" % (t, a, b, c, d))
    return report([
        ("P1 ||W - I|| at t = 1e-20 <= 1e-9", "%.3e" % nD[0], nD[0] <= 1e-9),
        ("P1 max ||W(t0=1e-30) - W(t0=1e-40)|| on [1e-20, 1/2] <= 1e-9", "%.3e" % dif, dif <= 1e-9),
        ("P2 ||W - I||/t^(1-rho) max/min on [1e-20, 1e-4] <= 1.5", "%.4f (%.4g..%.4g)" % (r1.max() / r1.min(),
                                                                                       r1.min(), r1.max()),
         r1.max() / r1.min() <= 1.5),
        ("P3 ||W - I||/t at 1e-20 over 1e-4 >= 1e4", "%.4g" % (rt[0] / rt[-1]), rt[0] / rt[-1] >= 1e4),
        ("P3 control rho = 0: ||W - I||/t max/min on [1e-20, 1e-4] <= 5", "%.4f" % (r0.max() / r0.min()),
         r0.max() / r0.min() <= 5),
    ])


def part_uniform():
    lam = LAM["base"]
    ts = np.concatenate([np.logspace(-20, -2, 91)[:-1], np.linspace(1e-2, T, 200)])
    qr, qv, rows = {}, {}, []
    for n in (4, 16, 64, 256, 1024):
        _, _, z, r = solve(n, lam, ts)
        nr = np.linalg.norm(r, axis=1) / np.linalg.norm(KS, axis=0)
        nz = np.linalg.norm(z, axis=1) / np.linalg.norm(KS, axis=0)
        if MUT == "weight":  # a = U(k + r_m): r_m = e^{nψ}(k + r) − k
            e = np.exp(n * psi(ts))[:, None, None]
            nr = np.linalg.norm(e * (KS + r) - KS, axis=1) / np.linalg.norm(KS, axis=0)
        if MUT == "ell":  # ψ_m = ψ − (ln t)/2 + const, from ℓ + ½: r_m = e^{n(ψ−ψ_m)}(k + r) − k, ψ_m(½) = ψ(½)
            e = np.exp(n * 0.5 * np.log(ts / T))[:, None, None]
            nr = np.linalg.norm((KS + r) / e - KS, axis=1) / np.linalg.norm(KS, axis=0)
        qr[n], qv[n] = n * nr.max(), n * nz.max()
        print("n = %4d  n sup||r||/||k|| = %.6g  n sup||v||/(e^(n psi) t ||k||) = %.6g" % (n, qr[n], qv[n]))
    _, _, _, r0 = solve(64, lam, ts, qs=0.0)
    planted = np.abs(r0).max()
    _, _, z2, r2 = solve(1024, lam, ts, rtol=1e-4 if MUT == "loose" else 1e-9)
    acc = max(abs(1024 * (np.linalg.norm(r2, axis=1) / np.linalg.norm(KS, axis=0)).max() / qr[1024] - 1),
              abs(1024 * (np.linalg.norm(z2, axis=1) / np.linalg.norm(KS, axis=0)).max() / qv[1024] - 1))
    if OUT:
        with open(OUT, "w") as f:
            f.write("n,q_r,q_v\n")
            for n in qr:
                f.write("%d,%.10e,%.10e\n" % (n, qr[n], qv[n]))
    for nm, q in (("q_r", qr), ("q_v", qv)):
        fin = bool(np.all(np.isfinite(list(q.values()))))  # inf <= 1.25 inf would otherwise pass
        rows.append(("P4 %s(1024)/%s(256) in [0.8, 1.25]" % (nm, nm), "%.4f" % (q[1024] / q[256]),
                     fin and 0.8 <= q[1024] / q[256] <= 1.25))
        rows.append(("P4 max_n %s(n) <= 1.25 %s(1024)" % (nm, nm), "%.4f" % (max(q.values()) / q[1024]),
                     fin and max(q.values()) <= 1.25 * q[1024]))
    rows.append(("planted Q = 0: sup||r|| <= 1e-9", "%.3e" % planted, planted <= 1e-9))
    rows.append(("accuracy: q_r, q_v(1024) at rtol 1e-9 against 1e-11, relative <= 1e-6", "%.3e" % acc, acc <= 1e-6))
    return report(rows)


def part_direct():
    lam, n, t1 = LAM["base"], 16, 1e-2
    ts = np.array([t1, T])
    _, c, z, _ = solve(n, lam, ts, bs=-1.0 if MUT == "bsign" else 1.0)
    a = [np.exp(n * psi(t)) * tpow(t, lam, 1) @ (KS + c[i]) for i, t in enumerate(ts)]
    v = [np.exp(n * psi(t)) * t * z[i] for i, t in enumerate(ts)]
    T0 = X @ np.diag(lam) @ XI

    def f(t, y):
        A, V = y[:6].reshape(2, 3), y[6:].reshape(2, 3)
        dA = ((n * ell(t) * np.eye(2) + T0 + t * T1(t)) @ A + t * Q(t) @ V) / t
        dV = R(t) @ A + S(t) @ V
        return np.concatenate([dA.ravel(), dV.ravel()])

    s = solve_ivp(f, (t1, T), np.concatenate([a[0].ravel(), v[0].ravel()]), method="DOP853", rtol=1e-12,
                  atol=1e-300)
    assert s.success, s.message
    aT, vT = s.y[:6, -1].reshape(2, 3), s.y[6:, -1].reshape(2, 3)
    ea = np.linalg.norm(aT - a[1]) / np.linalg.norm(a[1])
    ev = np.linalg.norm(vT - v[1]) / np.linalg.norm(v[1])
    return report([("P5 a(1/2): direct against scaled, relative <= 1e-8", "%.3e" % ea, ea <= 1e-8),
                   ("P5 v(1/2): direct against scaled, relative <= 1e-8", "%.3e" % ev, ev <= 1e-8)])


def part_docs():
    """Each row evaluates the counterexample that a review file's docstring names; --mut=input breaks one input of
    each row (named in its comment), so every row must then fail."""
    mp.mp.dps = 30
    brk = MUT == "input"
    el = lambda t: 1 / ((1 - t) * (2 - t))  # noqa: E731
    ps = lambda t: mp.log(t) / 2 - mp.log(1 - t) + mp.log(2 - t) / 2  # noqa: E731
    f2 = 1 if brk else 2  # the factor 2 of bw's exponent (broken: 1)

    def bw(c0, rho, t):
        return mp.exp(f2 * c0 * (mp.mpf(t) ** (1 - rho) if t > 0 else 0) / (1 - rho))  # 0^x = 0 for x < 0, as in Lean

    rows = []
    # integral_G at n = 2, a = 0, τ = 1/10 (broken: n = 4 in G = e^(nψ), τ = 1/5 in ℓ(τ), n for n/2).
    tau, n = mp.mpf(1) / 10, 4 if brk else 2
    lt = el(mp.mpf(1) / 5 if brk else tau)
    I = mp.quad(lambda s: mp.exp(n * ps(s)), [0, tau])
    E = mp.exp(n * ps(tau))
    den = (n if brk else n / 2) + 1  # the theorem's n/2 + a + 1 (broken: n + a + 1)
    rows += [("integral_G: l(1/10) < 0.585", "%.6f" % lt, lt < 0.585),
             ("integral_G: int_0^tau e^(2psi) >= e^(2psi(tau)) tau/2.17", "%.6g / %.6g" % (I, E * tau / 2.17),
              I >= E * tau / 2.17),
             ("integral_G: int_0^tau e^(2psi) > e^(2psi(tau)) tau/3 (the break)", "%.6g / %.6g" % (I, E * tau / 3),
              I > E * tau / 3),
             ("integral_G: int <= e^(2psi(tau)) tau/(n/2 + 1) (the theorem)", "%.6g / %.6g" % (I, E * tau / den),
              I <= E * tau / den)]
    # norm_AG at n = a = 0, ρ = ½, T = τ = ¼, A = τ^(−ρ), G = y = 1 (broken: ρ = 0).
    rho, T4 = (0 if brk else mp.mpf(1) / 2), mp.mpf(1) / 4
    lhs = T4 ** (-rho) * mp.quad(lambda s: 1, [0, T4])
    rows += [("norm_AG: |A(tau) int_0^tau G y| > T (the break)", "%.6g / %.6g" % (lhs, T4), lhs > T4),
             ("norm_AG: |A(tau) int_0^tau G y| <= T^(1-rho) (the theorem)", "%.6g / %.6g" % (lhs, T4 ** (1 - rho)),
              lhs <= T4 ** (1 - rho) and not brk)]
    # norm_kern with pw = diag(2, ½), pwi = diag(½, 2), κ = 2, B = 1 (broken: pw and pwi swapped).
    pw, pwi = np.diag([2.0, 0.5]), np.diag([0.5, 2.0])
    if brk:
        pw, pwi = pwi, pw
    kern = np.linalg.norm(pwi @ np.array([[0.0, 0], [1, 0]]) @ pw, 2)
    rows += [("norm_kern: ||pwi E21 pw|| > kappa B = 2 (the break)", "%.6g" % kern, kern > 2),
             ("norm_kern: ||pwi E21 pw|| <= kappa^2 B = 4 (the theorem)", "%.6g" % kern, kern <= 4 and not brk)]
    # transport at T0 = diag(0, ½), T1 = E21: u = (1, 2t + c't^½) solves t u' = (T0 + tT1)u (broken: T0 = 0, where
    # the column is (1, t)); W − I = t^(−T0)U − I = 2t^½ E21; the break's bound is 2bw(1, ½, ½)·t/(1 − ½).
    mu2 = 0 if brk else mp.mpf(1) / 2
    u2 = lambda t, cp: 2 * t + cp * t ** mp.mpf(0.5)  # noqa: E731
    res = max(abs(t * mp.diff(lambda x: u2(x, cp), t) - (mu2 * u2(t, cp) + t)) for t in (mp.mpf(1) / 10, mp.mpf(3) / 10)
              for cp in (0, 1))
    t4 = mp.mpf("1e-4")
    ent = t4 ** (-mu2) * u2(t4, 0) if not brk else t4  # broken: u2 = t solves t u2' = t, t^0 u2 = t
    bnd = 2 * bw(1, mp.mpf(1) / 2, mp.mpf(1) / 2) * t4 / (1 - mp.mpf(1) / 2)
    rows += [("transport: residual of t u2' = u2/2 + t u1 at t = .1, .3, c' = 0, 1", "%.3g" % res, res < 1e-20),
             ("transport: ||W - I|| = 2t^(1/2) > 4 bw(1,1/2,1/2) t at t = 1e-4 (the break)", "%.6g / %.6g" % (ent, bnd),
              ent > bnd)]
    # continuous_bw at c₀ = 1, ρ = 3/2 (broken: ρ = ½, where bw is continuous).
    r3 = mp.mpf(1) / 2 if brk else mp.mpf(3) / 2
    b8 = bw(1, r3, mp.mpf("1e-8"))
    rows += [("continuous_bw: bw(1, 3/2, 1e-8) < 1e-100, bw(1, 3/2, 0) = 1", "%.3g" % b8,
              b8 < mp.mpf("1e-100") and bw(1, r3, 0) == 1)]
    # bw_pos at c₀ = 0 (broken: c₀ = 1); one_le_bw and monotoneOn_bw at c₀ = −1, ρ = 0 (broken: c₀ = 1).
    cp0, cm = (1, 1) if brk else (0, -1)
    rows += [("bw_pos: bw(0, 0, 1) = 1, not > 1", "%.6g" % bw(cp0, 0, 1), not bw(cp0, 0, 1) > 1),
             ("one_le_bw: bw(-1, 0, 1) = e^-2 < 1", "%.6g" % bw(cm, 0, 1), bw(cm, 0, 1) < 1),
             ("monotoneOn_bw: bw(-1, 0, 1) < bw(-1, 0, 0)", "%.6g / %.6g" % (bw(cm, 0, 1), bw(cm, 0, 0)),
              bw(cm, 0, 1) < bw(cm, 0, 0))]
    # hasDerivAt_bw and integral_bw at c₀ = 1, ρ = 0, t = 1 (broken: bw's exponent without the factor 2).
    d = mp.diff(lambda x: bw(1, 0, x), 1)
    ib = mp.quad(lambda x: bw(1, 0, x), [0, 1])
    rows += [("hasDerivAt_bw: bw' = 2 bw != bw at t = 1", "%.6g / %.6g" % (d, bw(1, 0, 1)),
              abs(d - 2 * bw(1, 0, 1)) < 1e-20 and abs(d - bw(1, 0, 1)) > 1),
             ("integral_bw: int_0^1 bw = (bw(1) - 1)/2 != bw(1) - 1", "%.6g / %.6g" % (ib, bw(1, 0, 1) - 1),
              abs(ib - (bw(1, 0, 1) - 1) / 2) < 1e-20 and abs(ib - (bw(1, 0, 1) - 1)) > 1)]
    # volterra and volterra_kernel: x = 1 + L int_0^t x on [0, 3] at L = 1 (broken: L = 1/5).
    L = mp.mpf(1) / 5 if brk else 1
    x3 = mp.odefun(lambda t, x: L * x, 0, 1)(3)
    rows += [("volterra: x(3) = e^3 > 2 = 2M", "%.6g" % x3, x3 > 2 and abs(x3 - mp.e ** 3) < 1e-20)]
    # intervalIntegrable_of_bound: int_eps^1 ds/s = ln(1/eps) is unbounded (broken: s^(-1/2), integrable).
    pw_ = mp.mpf(1) / 2 if brk else 1
    ii = mp.quad(lambda s: s ** (-pw_), [mp.mpf("1e-30"), 1e-10, 1])
    rows += [("intervalIntegrable_of_bound: int_1e-30^1 ds/s > 60", "%.6g" % ii, ii > 60)]
    return report(rows)


def main():
    parts = {"order": part_order, "uniform": part_uniform, "direct": part_direct, "docs": part_docs}
    if PART not in parts:
        raise SystemExit("--part=" + "|".join(parts))
    print("#1135 row 15 check, part %s, mut %r" % (PART, MUT or None))
    bad = parts[PART]()
    print("FAIL: %d" % bad if bad else "ALL PASS")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
