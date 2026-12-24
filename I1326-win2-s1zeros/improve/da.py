"""prototype: differential approximants of F(t) = sum c_n t^n, sum_k P_k(t) theta^k F = R(t), theta = t d/dt,
in lapl.py's frame (coefficients extended to N, lapl.admissible, lapl.find_zero).  Planted families only."""
import statistics
import sys

sys.path.insert(0, r"D:/choptuik-s1zeros/solver/independent_second_zero")
import mpmath as mp

import lapl
import planted
import third_zero as tz


def da_extend(c, degs, K, N):
    """degs = (d_0, ..., d_m) of P_0..P_m with P_m(0) = 1; K = degree of R, -1 for none"""
    nd, m = len(c), len(degs) - 1
    cols = [(k, j) for k in range(m + 1) for j in range(degs[k] + 1) if not (k == m and j == 0)]
    cols += [("R", j) for j in range(K + 1)]
    assert len(cols) == nd, (degs, K, nd)
    A, b = mp.matrix(nd, nd), mp.matrix(nd, 1)
    for n in range(nd):
        for i, (k, j) in enumerate(cols):
            if k == "R":
                A[n, i] = -1 if j == n else 0
            else:
                A[n, i] = mp.mpf(n - j) ** k * c[n - j] if j <= n else 0
        b[n] = -mp.mpf(n) ** m * c[n]
    sol = mp.lu_solve(A, b)
    P = [[mp.mpc(0)] * (d + 1) for d in degs]
    P[m][0] = mp.mpc(1)
    R = [mp.mpc(0)] * (K + 1)
    for v, (k, j) in zip(sol, cols):
        if k == "R":
            R[j] = v
        else:
            P[k][j] = v
    f = list(c)
    for n in range(nd, N + 1):
        s = -R[n] if n <= K else mp.mpc(0)
        for k in range(m + 1):
            for j in range(1, min(degs[k], n) + 1):
                s += P[k][j] * mp.mpf(n - j) ** k * f[n - j]
        lead = mp.fsum(P[k][0] * mp.mpf(n) ** k for k in range(m + 1))
        f.append(-s / lead)
    return f, {}


def members(nd, order):
    """balanced degrees: the order + 1 polynomials (and R for order 1) share nd unknowns"""
    out = []
    if order == 1:
        for d1 in range(2, nd):
            for d0 in range(max(1, d1 - 2), d1 + 2):
                K = nd - d1 - (d0 + 1) - 1
                if -1 <= K <= d1 + 2 and abs(d1 - (nd - 2) / 3) <= 2:
                    out.append(((d0, d1), K))
    else:
        for d2 in range(2, nd):
            for d1 in range(max(1, d2 - 2), d2 + 1):
                d0 = nd - d2 - (d1 + 1) - 1
                if max(1, d2 - 3) <= d0 <= d2 + 1:
                    out.append(((d0, d1, d2), -1))
    return out


def node(sig, ncoef, x0, order):
    mp.mp.dps = lapl.DPS
    c = lapl.laplace_coeffs(tz.as_mpc(sig))
    zeta = lapl.domb_sykes(c, len(c) - 3)[0]
    xs = []
    tot = 0
    for nd in (ncoef, ncoef - 1, ncoef - 2):
        for degs, K in members(nd, order):
            tot += 1
            try:
                ct, info = da_extend(c[:nd], degs, K, tz.NSER)
            except ZeroDivisionError:
                continue
            ok, why = lapl.admissible(c, ct, zeta, abs(x0), info, nd)
            if [r for r in why if not r.startswith("A2")]:   # A2 off: apparent singularities with no weight
                continue
            x1, zi = lapl.find_zero(ct, x0)
            if zi["converged"] and abs(x1 - x0) <= 1.5:
                xs.append(complex(x1))
    return xs, tot


if __name__ == "__main__":
    family, ncoef = sys.argv[1], int(sys.argv[2])
    fam = tz.Planted(family, 1.187)
    mp.mp.dps = 50
    for w in ["1.18", "1.19", "1.20"]:
        mp.mp.dps = 50
        truth = complex(fam.x1(w))
        sig = tz.to_str(planted.noisy(fam.sigma(w, ncoef), 99, 1e-12))
        for order in (1, 2):
            xs, tot = node(sig, ncoef, mp.mpc("19", "0.1"), order)
            if not xs:
                print(f"{family} n {ncoef} w {w} order {order}: 0/{tot}")
                continue
            re, im = [x.real for x in xs], [x.imag for x in xs]
            med = complex(statistics.median(re), statistics.median(im))
            print(f"{family} n {ncoef} w {w} order {order}: {len(xs)}/{tot}, median error {abs(med - truth):.2e}, "
                  f"half-ranges {(max(re) - min(re)) / 2:.2e} {(max(im) - min(im)) / 2:.2e}", flush=True)
