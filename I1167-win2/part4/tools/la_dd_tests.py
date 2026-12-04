def dd_tests(check):
    """the double-double path against mpmath at 60 digits on planted ill-conditioned problems (Hilbert matrices of order 11 and 12, the
    1-norm condition 1e15 and 4e16; Vandermonde least squares at the 2-norm condition 2e14, 1e16 and 4e17), the old float64 path as the
    control that is off by many orders of magnitude, the guard, and the bits (hex) the cross-platform job hashes. Without multidouble
    the tests are skipped with a notice, unless LA_REQUIRE_DD is set (the CI sets it): then a missing package fails"""
    try:
        multidouble()
        import mpmath as mp
    except ImportError as e:
        if os.environ.get("LA_REQUIRE_DD"):
            check(f"the double-double path is installed (LA_REQUIRE_DD is set): {e}", False)
            return False
        print(f"skip  the double-double tests: {e}")
        return True
    global UDD
    good = True

    def sub(name, cond):
        nonlocal good
        good &= bool(cond)
        check(name, cond)

    mp.mp.dps = 60
    mpm = lambda a: mp.matrix([[mp.mpf(float(x)) for x in row] for row in np.atleast_2d(a)])
    norm1_mp = lambda M: max(sum(abs(M[i, j]) for i in range(M.rows)) for j in range(M.cols))
    rel = lambda x, ref: float(max(abs(mp.mpf(float(a)) - b) for a, b in zip(x, ref)) / max(abs(b) for b in ref))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")                          # np.polyfit's RankWarning: the control is meant to be ill-conditioned
        for n in (11, 12):
            H = hilbert(n)
            Hm = mpm(H)
            cond = float(norm1_mp(Hm) * norm1_mp(Hm ** -1))
            ref = mp.lu_solve(Hm, mp.matrix([1] * n))
            e_dd, e_inv = rel(dd_solve(H, np.ones(n)), ref), rel(dd_inv(H) @ np.ones(n), ref)
            e_np = rel(np.linalg.solve(H, np.ones(n)), ref)
            sub(f"dd_solve and dd_inv of the Hilbert matrix of order {n} (float64 entries, cond_1 {cond:.1e}): {e_dd:.0e} and {e_inv:.0e} from mpmath; "
                f"np.linalg.solve {e_np:.0e}", 1e15 < cond < 1e18 and e_dd < 4e-16 and e_inv < 1e-13 and e_np > 1e4 * e_dd)
        t = np.linspace(0.0, 1.0, 40)
        y = np.exp(t)
        for n in (20, 22, 24):
            A = np.vander(t, n, increasing=True)
            Am = mpm(A)
            cond2 = float(mp.svd_r(Am, compute_uv=False)[0] / mp.svd_r(Am, compute_uv=False)[n - 1])
            ref, _ = mp.qr_solve(Am, mp.matrix([mp.mpf(float(v)) for v in y]))
            f = lstsq(A, y)
            e_dd, e_np = rel(f.x, ref), rel(np.linalg.lstsq(A, y, rcond=None)[0], ref)
            e_pf = rel(polyfit(t, y, n - 1)[::-1], ref)
            e_npf = rel(np.polyfit(t, y, n - 1)[::-1], ref)
            sub(f"lstsq and polyfit, Vandermonde 40 x {n} (cond_2 {cond2:.1e}): {e_dd:.0e} and {e_pf:.0e} from mpmath; np.linalg.lstsq {e_np:.0e}, np.polyfit {e_npf:.0e}",
                1e14 < cond2 < 1e18 and e_dd < 1e-15 and e_pf < 1e-15 and e_np > 1e3 * e_dd and e_npf > 1e3 * e_dd)
        A = np.vander(t, 20, increasing=True)
        f = lstsq(A, y)
        Am = mpm(A)
        covm = (Am.T * Am) ** -1
        resm = mp.qr_solve(Am, mp.matrix([mp.mpf(float(v)) for v in y]))[1]
        sub("lstsq's (A^T A)^-1 of the 40 x 20 Vandermonde matrix (cond(A^T A) 5e28, past float64's 1e16 and the SVD route's reach) has the diagonal "
            "to 1e-14 of mpmath's, and its residual b - A x has the norm of mpmath's to 1e-10",
            max(abs(float(f.cov[i, i]) / float(covm[i, i]) - 1) for i in range(20)) < 1e-14
            and abs(float(np.linalg.norm(f.resid)) / float(resm) - 1) < 1e-10)
    H = hilbert(8)
    w_ref = mp.eigsy(mpm(H), eigvals_only=True)
    r = eigh(H, rtol=1.0)
    w_np = np.linalg.eigvalsh(H)
    e_dd = max(float(abs(mp.mpf(float(a)) - b) / b) for a, b in zip(r.w, w_ref))
    e_np = max(float(abs(mp.mpf(float(a)) - b) / b) for a, b in zip(w_np, w_ref))
    sub(f"eigh of the Hilbert matrix of order 8: every eigenvalue to {e_dd:.0e} relative from mpmath (the smallest is 1e-10), and the eigenvectors "
        f"orthonormal; np.linalg.eigvalsh {e_np:.0e}", e_dd < 4e-16 and e_np > 1e-8 and abs(r.v.T @ r.v - np.eye(8)).max() < 1e-15
        and abs(r.v @ np.diag(r.w) @ r.v.T - H).max() < 1e-15)
    sub("the guard refuses what double-double cannot keep: the diagonal matrix of 1 and 1e-26 (cond 1e26, cond * 2**-106 = 1e-6) at the default "
        "rtol and passes it at rtol 1e-5; a matrix of cond 1e30 does not converge and is refused whatever rtol",
        other_error(dd_inv, np.diag([1.0, 1e-26])) is IllConditioned and (dd_inv(np.diag([1.0, 1e-26]), rtol=1e-5) == np.diag([1.0, 1e26])).all()
        and other_error(dd_inv, np.diag([1.0, 1e-30]), rtol=math.inf) in (None, IllConditioned) and other_error(dd_inv, hilbert(20), rtol=math.inf) is IllConditioned)
    UDD = 0.0                                                   # the control: a blind guard lets cond 1e26 through
    try:
        blind = other_error(dd_inv, np.diag([1.0, 1e-26])) is None
    finally:
        UDD = 2.0 ** -106
    sub("control: with the unit roundoff set to 0 the guard is blind to cond 1e26 and the refusal above is not seen (it can fail)", blind)
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        MARKS.clear()
        m = dd_inv(np.diag([1.0, 1e-26]), noise="mark")
    sub("noise='mark' returns the inverse as a Noisy array with its cond, records the call and warns", isinstance(m, Noisy) and m.cond > 1e25
        and len(MARKS) == 1 and MARKS[0][0] == "dd_inv" and len(w) == 1)
    MARKS.clear()
    sub("eigh refuses a repeated eigenvalue (gap 0, the eigenvectors are not determined) and accepts it at rtol inf; lstsq refuses dependent columns",
        other_error(eigh, np.eye(3)) is IllConditioned and (eigh(np.eye(3), rtol=math.inf).w == 1.0).all()
        and other_error(lstsq, np.ones((5, 2)), np.arange(5.0)) is ValueError)
    return good


