"""Part 2 of check_b2m.py (run by it with exec): the real M = 3 system on a grid of 32 angles.

The unknowns are the real coefficients of cos μθ and sin μθ: 4 each for p and m (μ = 1, 3), 5 each for b and c
(1, cos 2θ, sin 2θ, cos 4θ, sin 4θ), 18 = 8N + 2 in all. Fields are their values at θ_j = 2πj/32; a product is the
pointwise product, projected onto the result's harmonics by a DFT on the grid (exact here: no product has a harmonic
past 8, and 32 − 8 > 4).
"""
G = 32
TH = [2 * mp.pi * j / G for j in range(G)]
EX = {k: [mp.expj(k * t) for t in TH] for k in range(-12, 13)}
VB = [("c", 1), ("s", 1), ("c", 3), ("s", 3)]
WB = [("c", 0), ("c", 2), ("s", 2), ("c", 4), ("s", 4)]
CS = {(kd, k): [mp.cos(k * t) if kd == "c" else mp.sin(k * t) for t in TH] for kd, k in VB + WB}
VS, WS = Od(3), Ev(3)


def dft(f, k):
    return mp.fsum(f[j] * EX[-k][j] for j in range(G)) / G


def field(co, basis):
    return [mp.fsum(a * CS[bk][j] for a, bk in zip(co, basis)) for j in range(G)]


def coords(f, basis):
    out = []
    for kd, k in basis:
        z = dft(f, k)
        out.append(mp.re(z) if k == 0 else (2 * mp.re(z) if kd == "c" else -2 * mp.im(z)))
    return out


def projg(f, S, deriv=False):
    cs = {k: dft(f, k) * (mp.mpc(0, k) if deriv else 1) for k in S}
    return [mp.re(mp.fsum(cs[k] * EX[k][j] for k in S)) for j in range(G)]


def mul(f, g):
    return [a * b for a, b in zip(f, g)]


def add(*terms):
    return [mp.fsum(s * f[j] for s, f in terms) for j in range(G)]


def rhs_grid(n, x, om, y, half):
    p, m = field(y[0:4], VB), field(y[4:8], VB)
    b, c = field(y[8:13], WB), field(y[13:18], WB)
    bm1 = [t - 1 for t in b]
    cb = projg(mul(c, bm1), WS)
    upm = add((1, p), (1, m))
    hn = 0 if half else mp.mpf(n) / 2
    Rp = add((-(om * x), projg(p, VS, True)), (n - 1, projg(mul(cb, p), VS)), (-1, projg(mul(c, p), VS)),
             (hn, projg(mul(c, upm), VS)))
    Rm = add((-(om * x), projg(m, VS, True)), (-(n - 1), projg(mul(cb, m), VS)), (1, projg(mul(c, m), VS)),
             (-hn, projg(mul(c, upm), VS)))
    Cg = mp.matrix(4, 4)
    for j, bj in enumerate(VB):
        col = coords(projg(mul(c, CS[bj]), VS), VB)
        for i in range(4):
            Cg[i, j] = col[i]
    I4 = mp.eye(4)
    px = mp.lu_solve(x ** 2 * I4 - x * Cg, mp.matrix(coords(Rp, VB)))
    mx = mp.lu_solve(x ** 2 * I4 + x * Cg, mp.matrix(coords(Rm, VB)))
    pq = projg(add((1, mul(p, p)), (1, mul(m, m))), WS)
    bx = coords(add((1 / x, projg(mul(b, pq), WS)), (-(n - 1) / x, projg(mul(b, bm1), WS))), WB)
    cx = coords(add(((n - 1) / x, cb)), WB)
    return [px[i] for i in range(4)] + [mx[i] for i in range(4)] + bx + cx


def F1_grid(x, y):
    om = mp.mpf("3.82")
    half = MUT == "half"
    return [a - b for a, b in zip(rhs_grid(1, x, om, y, half), rhs_grid(0, x, om, y, half))]


cr = real_c(3)
c_co = [mp.re(cr[0]), 2 * mp.re(cr[2]), -2 * mp.im(cr[2]), 2 * mp.re(cr[4]), -2 * mp.im(cr[4])]
gam, _ = herm_gammas(3, cr)
p_co = [mp.mpf(rng.uniform(-1, 1)) for _ in range(4)]
y0 = p_co + [-t for t in p_co] + [mp.mpf(1), 0, 0, 0, 0] + c_co
# the grid field c has the coefficients cr: a check of the conversion
cgrid = field(c_co, WB)
conv_err = max(abs(dft(cgrid, k) - cr.get(k, 0)) for k in range(-6, 7))
for x in (mp.mpf("2.5"), mp.mpf("0.9")):
    F1g = lambda y: F1_grid(x, y)
    f0 = vnorm(F1g(y0))
    J = jacobian(F1g, y0)
    pred = ([lam_pred(x, cr[0])] * 4 if MUT == "diag" else [lam_pred(x, g) for g in gam]) + [lb_pred(x)] * 5 + \
        [mp.mpf(0)] * 9
    d = match(eigs(J), pred)
    r1, _ = rank(J)
    r2, _ = rank(J * J)
    imag = max(abs(J[i, j].imag) if isinstance(J[i, j], mp.mpc) else 0 for i in range(18) for j in range(18))
    check(conv_err < TOL and f0 < TOL and d < TOL and r1 == r2 == 9 and imag == 0,
          "x %s: 18×18 real Jacobian; eigenvalues against λ_u(γᵢ), −1/x ×5, 0 ×9: %s; rank 𝒥 %d, 𝒥² %d; 𝓕₁ at the "
          "point %s; coefficients of c on the grid %s" % (mp.nstr(x, 3), mp.nstr(d, 2), r1, r2, mp.nstr(f0, 2),
                                                          mp.nstr(conv_err, 2)))
