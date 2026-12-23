
# ---------------------------------------------------------------------------------------------------- the nu-uniform growth lemma (10.18, Part A)
def _zpar(par, s):
    """sum of k^-s over k in the class par: 'a' all k >= 1, 'e' even k >= 2, 'o' odd k >= 1 (s > 1)"""
    z = arb(s).zeta()
    return z if par == "a" else (z / arb(2) ** s if par == "e" else z * (1 - arb(2) ** (-s)))


def _pair_exact(al, be, pe, pm, nu, inv):
    """sum over k in class pe, m = nu - k in class pm (m >= 1) of k^-al m^-be; inv[s][k] = k^-s as arb"""
    tot = arb(0)
    for k in range(1 if pe == "o" else 2, nu, 2):
        m = nu - k
        assert (m % 2 == 1) == (pm == "o")
        tot += inv[al][k] * inv[be][m]
    return tot


def _pair_an(al, be, pe, pm, Nd):
    """upper bound of nu^min(al, be) sum_{k + m = nu} k^-al m^-be for every nu >= Nd, (al, be) = (2, 2) or (2, 1).  Every pair has k <= nu / 2 or m < nu / 2,
    and (1 - s)^-b <= 1 + (2^b - 1) 2 s on [0, 1/2] (convexity), so with H = 1 + ln(nu / 2) >= sum_{k <= nu / 2} 1 / k:
    (2, 2): Z(pe, 2) + Z(pm, 2) + 12 H / nu;  (2, 1): Z(pe, 2) + (3 H + 3) / nu.  Both fall with nu."""
    H = 1 + (arb(Nd) / 2).log()
    if (al, be) == (2, 2):
        return _zpar(pe, 2) + _zpar(pm, 2) + 12 * H / Nd
    assert (al, be) == (2, 1)
    return _zpar(pe, 2) + (3 * H + 3) / Nd


def _pairsup(al, be, pe, pm, lo, Nd, inv):
    """sup over every nu >= lo (of the class the parities give) of nu^min(al, be) sum k^-al m^-be: the exact value for lo <= nu <= Nd, the closed bound beyond"""
    par = 0 if pe == pm else 1
    best = _pair_an(al, be, pe, pm, Nd)
    for nu in range(lo, Nd + 1):
        if nu % 2 != par:
            continue
        v = _pair_exact(al, be, pe, pm, nu, inv) * arb(nu) ** min(al, be)
        if v.upper() > best.upper():
            best = v
    return best.upper()


def _psi_co(Cr, nu):
    """the coefficients of the numerator N(j) of Psi (as Crude.psi_bound builds it), for a number nu"""
    I, w = Cr.I, Cr.w
    z = I * w * (nu - 1)

    def P(kap):
        return acb_poly([(2 + 3 * I * kap * w - kap * kap * w * w) / 4, acb(3) / 2 + I * kap * w, 1])

    def Pm(kap):
        c0 = (2 + 3 * I * kap * w - kap * kap * w * w) / 4
        b = acb(3) / 2 + I * kap * w
        return acb_poly([c0 - b + 1, b - 2, 1])
    Ng = (P(1) - P(nu) + acb_poly([z / 2, z / 2])) * Pm(1)
    extra = acb_poly([2 + I * nu * w, 2]) * acb_poly([-1, 2]) * acb_poly([0, 1]) * (z / 8)
    return ((Ng + extra).coeffs() + [acb(0)] * 5)[:5]


def psi_const(Cr, nu0):
    """psi1 with Psi_nu <= psi1 nu for every nu >= nu0 (j0 = 2 nu).  n_i(nu), the coefficient of j^i in N, is a polynomial of degree <= 2 in nu: fitted exactly on nu = 1, 2, 3
    and checked at nu = 5, 9, 41 (to 1e-40).  Psi_nu = |n2| + |n1| / (2 nu) + |n0| / (4 nu^2) <= sum of the absolute coefficients times powers of nu, falling in nu once divided by nu."""
    cs = {n: _psi_co(Cr, acb(n)) for n in (1, 2, 3)}
    al = {}
    for i in range(3):
        a2 = (cs[3][i] - 2 * cs[2][i] + cs[1][i]) / 2
        a1 = cs[2][i] - cs[1][i] - 3 * a2
        a0 = cs[1][i] - a1 - a2
        al[i] = (a0, a1, a2)
    for n in (5, 9, 41):
        co = _psi_co(Cr, acb(n))
        for i in range(3):
            assert abs(co[i] - (al[i][0] + al[i][1] * n + al[i][2] * n * n)) < arb("1e-40"), (n, i)
        assert abs(co[3]).upper() < arb("1e-40"), n
    a22 = abs(al[2][2])
    assert a22.upper() < arb("1e-40"), a22                  # n2 has no nu^2: Psi is of order nu
    ab = {(i, c): abs(al[i][c]) for i in range(3) for c in range(3)}
    n0 = arb(nu0)
    psi1 = (ab[2, 1] + ab[2, 0] / n0
            + (ab[1, 2] + ab[1, 1] / n0 + ab[1, 0] / n0 ** 2) / 2
            + (ab[0, 2] / n0 + ab[0, 1] / n0 ** 2 + ab[0, 0] / n0 ** 3) / 4)
    return psi1.upper(), {k: v.upper() for k, v in ab.items()}


def theta_bound(w, nu0, pieces=400):
    """theta >= |a^1_j / a^nu_j| for every nu >= nu0 and j < 2 nu: the ratio is increasing in j, so j = 2 nu - 1; with x = 1 / nu in [0, 1 / nu0] (split in pieces, ball arithmetic)
    |r|^2 <= F1 F2, F1 = ((2 - x/2)^2 + w^2 x^2 / 4) / ((2 - x/2)^2 + w^2 / 4), F2 = (4 + w^2 x^2 / 4) / (4 + w^2 / 4)"""
    best = arb(0)
    for i in range(pieces):
        x = (arb(i) / (pieces * nu0)).union(arb(i + 1) / (pieces * nu0))
        A = (2 - x / 2) ** 2
        F1 = (A + w * w * x * x / 4) / (A + w * w / 4)
        F2 = (4 + w * w * x * x / 4) / (4 + w * w / 4)
        v = (F1 * F2).sqrt().upper()
        if v > best:
            best = v
    return best


def kernel_consts(Cr, nu0, theta):
    """kappa1..kappa4 for nu >= nu0 (m <= nu), all j in 1..2nu - 1; E_j = cc_j / |a^nu_j| <= (j + 1) / ((2j + 1) sqrt((j + 1/2)^2 + w_nu^2)), w_nu = nu w / 2:
      kappa1 >= sup_j E_j (2j - 1 + m w) / r_{j-1} + 1 / |a^nu_j|, with E_j (2j - 1 + m w) <= 2 sqrt2 (j + 1) / (2j + 1) and 1 / |a^nu_j| <= 1 / (2 w_nu) + 1 / (2 w_nu^2);
      kappa2 >= nu sup_j E_j / r_{j-1}       <= (2 / w) sup_j (j + 1) / ((2j + 1) r_{j-1});
      kappa3 >= sup_j |r_j| (cc_j (U_j + m w V'_j) + V_j) <= (4/3) (B_a / (nu0 w) + B_b) + theta B_b   (r_j U_j <= B_a, r_j V'_j <= B_b, V_j <= B_b, (j + 1) / (2j + 1) <= 2/3);
      kappa4 >= nu sup_j |r_j| cc_j V'_j      <= (2 / w)(2 / 3) B_b.
    r_{j-1} for j <= J0 = 200 from the exact table (lower ends), beyond it r_{j-1} >= j - 1/2 (B1 of 10.10.2)."""
    w = Cr.w
    w0 = nu0 * w / 2
    J0 = 200
    s2 = arb(2).sqrt() * 2
    k1 = k2 = arb(0)
    for j in range(1, J0 + 1):
        rl = Cr.r[j - 1].lower()
        k1 = max(k1, (s2 * (j + 1) / (2 * j + 1) / rl).upper())
        k2 = max(k2, ((j + 1) / (arb(2 * j + 1) * rl)).upper())
    far = (s2 * arb(2) / 3 / (J0 + arb(1) / 2)).upper()
    k1 = max(k1, far) + (1 / (2 * w0) + 1 / (2 * w0 * w0)).upper()
    k2 = max(k2, (arb(2) / 3 / (J0 + arb(1) / 2)).upper()) * 2 / w
    k3 = (arb(4) / 3 * (Cr.Ba / (nu0 * w) + Cr.Bb) + theta * Cr.Bb).upper()
    k4 = (arb(4) / (3 * w) * Cr.Bb).upper()
    return k1.upper(), k2.upper(), k3, k4


def uniform_lemma(K, nu0=151, Nd=1500, nugate=251, quiet=False):
    """Part A of 10.18.  Hypothesis H(K): for every odd m, X_m <= xh K^m m^-2, vs_m <= vh K^m m^-1, eps_m <= eh K^m m^-1 (the quantities of Crude; X_1 = 1, vs_1 = eps_1 = 0).
    Base: the orders m <= nu0 - 2 from Crude, in arb.  Step (nu >= nu0 odd): from H for the orders <= nu - 2 and the uniform constants, the bounds of gamma_k, G_k, Gb_n, Q_nu,
    S1, Lam, C2 (a = 2, pair sums of class (2,2) and (2,1)) give X_nu, vs_nu, eps_nu at most F(xh, vh, eh) K^nu nu^-2, K^nu nu^-1, K^nu nu^-1; F has nonnegative
    coefficients, so xh, vh, eh with F <= (xh, vh, eh), base <= (xh, vh, eh) close the induction.  Returns (ok, dict)."""
    t0 = time.time()
    ctx.prec = 200
    Cr = Crude(max(nugate, nu0))
    for nu in range(3, max(nugate, nu0) + 1, 2):
        Cr.add_order(nu)
    K = arb(K) if not isinstance(K, arb) else K
    w, tau, cS, cb = Cr.w, Cr.tau.upper(), Cr.cS.upper(), Cr.cbar.upper()
    Ba, Bb, Ths, Thv, Thd = Cr.Ba.upper(), Cr.Bb.upper(), Cr.Ths.upper(), Cr.Thv.upper(), Cr.Thd.upper()
    r1l = Cr.r1.lower()
    inv = {1: [None] + [1 / arb(k) for k in range(1, Nd + 2)], 2: [None] + [1 / arb(k) ** 2 for k in range(1, Nd + 2)]}
    P_g = _pairsup(2, 2, "o", "o", 2, Nd, inv)                     # k^2 sum over odd k1 of (k1 (k - k1))^-2, k even >= 2
    P_ee = _pairsup(2, 2, "e", "e", 4, Nd, inv)
    T1 = _pairsup(2, 2, "e", "o", nu0, Nd, inv)
    T2 = _pairsup(2, 1, "e", "o", nu0, Nd, inv)
    T2e = _pairsup(2, 1, "e", "e", nu0 - 1, Nd, inv)
    theta = theta_bound(w, nu0)
    k1, k2, k3, k4 = kernel_consts(Cr, nu0, theta)
    if MUT == "uni_kappa":                                          # a kernel constant ten times too small
        k1, k3 = k1 / 10, k3 / 10
    psi1, _ = psi_const(Cr, nu0)
    f0 = (arb(2 * nu0) ** 2 / (arb(2 * nu0) ** 2 - arb(1) / 4)).upper()
    ke = (arb(2 * nu0 + 4) / (2 * nu0 + 2)).upper()
    c1 = (cb * (2 + w / 2) * f0 + 1).upper()
    a1b = (cb * w * f0).upper()
    wsum = 1 / (1 - theta)
    if MUT == "uni_w1":                                             # the weights |rho_j / rho_l| <= 1 only: the sum over j < 2 nu costs 2 nu (nu = 10^5)
        wsum = arb(2 * 10 ** 5)
    # base
    Xb = {m: Cr.X[m].upper() for m in range(1, nu0 - 1, 2)}
    y0 = [max(Xb[m] * arb(m) ** 2 / K ** m for m in Xb),
          max((Cr.vs[m].upper() * arb(m) / K ** m for m in Xb)),
          max((Cr.eps[m].upper() * arb(m) / K ** m for m in Xb))]
    y0[0] = max(y0[0], 1 / K)
    y0 = [v.upper() for v in y0]

    def F(y):
        xh, vh, eh = y
        gh = xh * xh / 8 * P_g
        den = 1 - cS * tau * gh * P_ee
        if not den.lower() > 0:
            return None
        gG = tau * gh / den
        den2 = 1 - gh * P_ee / w
        if not den2.lower() > 0:
            return None
        gb = gh / w / den2
        qh = gb * (arb(nu0) / (nu0 - 1)) ** 2 / K
        lam = gG * xh * T1 * (cb * Ths + Thd) / nu0 + gG * cb * Thv * vh * T2
        s1 = (arb(nu0) / (nu0 - 1)) / K * gh * (1 / arb(nu0 - 1) + arb(3) / 2 * gb * T2e)
        c2 = psi1 * qh + a1b * s1 + gh * T2 * (c1 * eh + cb * f0 * vh) + lam
        vn = xh * T1 * (gh * (2 / arb(nu0) + w / r1l) + gG * (Ba / nu0 + w * Bb)) + vh * T2 * (gh / r1l + gG * Bb)
        en = ke * c2
        xn = qh * (1 + (1 + theta) * wsum) + c2 * arb(nu0) / (2 * nu0 - 1) + wsum * (xh * T1 * (gh * k1 + gG * k3) + vh * T2 * (gh * k2 + gG * k4))
        return [xn.upper(), vn.upper(), en.upper()], dict(gh=gh, gG=gG, gb=gb, qh=qh, c2=c2, lam=lam, s1=s1)
    y = y0
    ok = False
    for it in range(400):
        r = F(y)
        if r is None:
            break
        yn = [max(a, b) for a, b in zip(y0, r[0])]
        if all(a <= b for a, b in zip(r[0], y)):
            ok = True
            break
        y = yn
        if y[0] > 1e20:
            break
    out = dict(K=K, xh=y[0], vh=y[1], eh=y[2], ok=ok, theta=theta, k=(k1, k2, k3, k4), psi1=psi1, P=(P_g, P_ee, T1, T2, T2e), y0=y0)
    if not ok:
        return False, out
    # gates against the computed orders (every odd nu <= nugate): the hypothesis dominates Crude, and so do the derived bounds
    xh, vh, eh = y
    r = F(y)
    d = r[1]
    out.update(d)
    good = True
    worst = {}

    def gate(name, actual, bound):
        nonlocal good
        q = (actual / bound).upper()
        worst[name] = max(worst.get(name, arb(0)), q)
        if not q <= 1:
            good = False
    for nu in range(3, nugate + 1, 2):
        gate("X", Cr.X[nu].upper(), xh * K ** nu / arb(nu) ** 2)
        if nu >= 3:
            gate("vs", Cr.vs[nu].upper(), vh * K ** nu / nu)
            gate("eps", Cr.eps[nu].upper(), eh * K ** nu / nu)
        gate("Q", Cr.Q[nu].upper(), d["qh"] * K ** nu / arb(nu) ** 2)
    for k in range(2, nugate, 2):
        gate("gamma", Cr.gam[k].upper(), d["gh"] * K ** k / arb(k) ** 2)
        gate("G", Cr.G[k].upper(), d["gG"] * K ** k / arb(k) ** 2)
        gate("Gb", Cr.Gb[k].upper(), d["gb"] * K ** k / arb(k) ** 2)
    for nu in range(max(nu0, 5), nugate + 1, 2):
        gate("Psi", Cr.parts[nu]["psi"].upper(), psi1 * nu)
        gate("C2", Cr.parts[nu]["C2"].upper(), d["c2"] * K ** nu / nu)
    out["gates"] = {k: float(v.upper().mid().str(6, radius=False)) for k, v in worst.items()}
    out["gates_ok"] = good
    out["seconds"] = time.time() - t0
    return ok and good, out
