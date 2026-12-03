"""Timing only: cost of the dd module's constraint solve and right-hand side at dx 4e-4 and 1e-4, against main's."""
import sys, time
import numpy as np
sys.path.insert(0, sys.argv[1])
import ell_collapse_dd as dd
sys.path.insert(0, sys.argv[2])
import ell_collapse as ec
n = 28.068824
for dx in (4e-4, 1e-4):
    r = dd.make_grid(dx, 0.05, 30.0)
    chi, X, Pt = dd.initial_data(r, 0.01, 3.0, 1.0)
    arr, consts = dd._coeffs(dx, 0.05, r.size - 1, n, 0.5)
    ar = np.ascontiguousarray(np.concatenate([arr["cX"], arr["cPp"], arr["cPm"], arr["sc"]]))
    s = dd._LAST_ID[3].copy(); N = r.size
    a = np.zeros((2, N)); a[0] = 1; b = np.zeros((2, N)); b[0] = 1; al = np.zeros((2, N)); al[0] = 1
    ln = np.zeros((2, N)); mu = np.zeros(N); wk = np.zeros((10, N))
    F = np.zeros((2, N)); G = np.zeros((2, N)); out = np.zeros_like(s)
    dd.solve_constraints(s, a, b, al, mu, ln, wk, arr["r"], arr["h"], arr["p0"], arr["rp0"], arr["qc"])
    dd.compute_rhs(s, out, b, al, consts, ar, F, G)
    K = 200
    t0 = time.perf_counter()
    for _ in range(K): dd.solve_constraints(s, a, b, al, mu, ln, wk, arr["r"], arr["h"], arr["p0"], arr["rp0"], arr["qc"])
    t1 = time.perf_counter()
    for _ in range(K): dd.compute_rhs(s, out, b, al, consts, ar, F, G)
    t2 = time.perf_counter()
    with np.errstate(divide="ignore"):
        pw = np.stack([r ** (n - 1), r ** -1.0, r ** (n - 2), r ** -2.0, r ** n, r ** (n + 1)])
    pw[:, 0][~np.isfinite(pw[:, 0])] = 0.0
    c64, X64, P64 = s[0].copy(), s[2].copy(), s[4].copy()
    a1, al1, mu1 = np.ones(N), np.ones(N), np.zeros(N); d1, d2, d3 = np.zeros(N), np.zeros(N), np.zeros(N)
    ec.solve_constraints(r, c64, X64, P64, n, 0, 0.0, a1, al1, mu1, pw); ec.compute_rhs(r, c64, X64, P64, a1, al1, n, 0, 0.0, d1, d2, d3, 0.5, pw)
    t3 = time.perf_counter()
    for _ in range(K): ec.solve_constraints(r, c64, X64, P64, n, 0, 0.0, a1, al1, mu1, pw)
    t4 = time.perf_counter()
    for _ in range(K): ec.compute_rhs(r, c64, X64, P64, a1, al1, n, 0, 0.0, d1, d2, d3, 0.5, pw)
    t5 = time.perf_counter()
    us = lambda x: 1e6 * x / K / N * 1e3
    print(f"dx {dx:g} N {N}: per point, ns: dd constraints {us(t1-t0):.0f}, dd rhs {us(t2-t1):.0f}; "
          f"f64 constraints {us(t4-t3):.1f}, f64 rhs {us(t5-t4):.1f}")
