"""step_probe.py CKPT: one box real-leg step from a stored state, JX*cW + H with the box's ball sets and again with every ball
replaced by its midpoint; W05 of both compared with each other and with the FD over the same step (+-1, +-2, d = 1e-22)."""
import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
from flint import acb, arb, acb_mat, ctx
import certify_M as CM, certify_M_sys as CS, certify_M_lohner as CL, certify_M2_lohner as C2, validated_int as VI, la
ctx.prec = CM.PREC
d = json.load(open(sys.argv[1]))
t0 = float.fromhex(d["t"]); h = float.fromhex(d["h"])
c, Q, q, var, w2, pdx = C2.load2(d["sets"])
NT, NJ = CM.orders(5)
lo = C2.LohnerM2(CS.SysM(5), c, Q, q, NT, var, w2, pdx, NJ)
s = lo.s; n = s.n; nd = s.nd
leg = CS.legs_for(CM.path_for(5))[2]
pidx = C2.pair_index(6)
mid = lambda z: acb(z.real.mid(), z.imag.mid())
midM = lambda M: acb_mat([[mid(M[i, j]) for j in range(M.ncols())] for i in range(M.nrows())])
hh = acb(h)
V0 = lo.var_box(); W = lo.W_box(); VX = lo.VX_box(V0, W); X = lo.YX_box(V0, W)
cW = lo.w2[0]
P = len(lo.pairs)
def JH(Xs, VXs):
    _, ctxX = CL.taylor_Y(s, leg, acb(t0), Xs, NJ)
    VkX, AkX = C2.taylor_VA(s, ctxX, NJ)
    JX = C2.horner(VkX, hh, NJ)
    beta = C2.pair_sources(s, ctxX, VkX, VXs, lo.pairs, NJ - 1)
    Psi = C2.psi_coeffs(AkX, beta, acb_mat(n, P), NJ)
    return JX, C2.horner(Psi, hh, NJ)
JXb, Hb = JH(X, VX)
Xp = [mid(x) for x in X]
JXp, Hp = JH(Xp, midM(VX))
Wb = midM(JXb * cW + Hb); Wp = midM(JXp * cW + Hp)
col = pidx[(0, 5)]
def rel(A, B, p=col):
    num = max(float(abs(A[i, p] - B[i, p]).upper()) for i in range(n))
    return num / max(float(abs(B[i, p]).upper()) for i in range(n))
def mx(A): return max(float(abs(A[i, j]).upper()) for i in range(A.nrows()) for j in range(A.ncols()))
def dmx(A, B): return mx(A - B) / mx(B)
JXm, Hm = JH(X, midM(VX))
JXq, Hq = JH(Xp, VX)
print(f"t0 {t0:.6f} h {h:.4e}")
print(f"JX ball X vs point X: {dmx(midM(JXb), midM(JXp)):.3e}   H ball (X, VX) vs point: {dmx(midM(Hb), midM(Hp)):.3e}")
print(f"H: ball X + point VX vs point: {dmx(midM(Hm), midM(Hp)):.3e};  point X + ball VX vs point: {dmx(midM(Hq), midM(Hp)):.3e}")
print(f"JX: from X ball with VX point same as above: {dmx(midM(JXm), midM(JXp)):.3e}")
# the product
prod = JXb * cW
man = acb_mat(n, P)
for i in range(n):
    for j in range(P):
        a = acb(0)
        for k in range(n):
            a = a + JXb[i, k] * cW[k, j]
        man[i, j] = a
print(f"JX*cW  acb_mat product vs entrywise sum (mid): {dmx(midM(prod), midM(man)):.3e}")
scale = max(float(abs(Wb[i, col]).upper()) for i in range(n))
cp = lambda A, B: max(float(abs(A[i, col] - B[i, col]).upper()) for i in range(n)) / scale
PB, PP = midM(JXb * cW), midM(JXp * cW)
print(f"column 05, relative to max|W05|: max|JX cW| ball {max(float(abs(PB[i, col]).upper()) for i in range(n))/scale:.2e}, max|H| {max(float(abs(Hb[i, col]).upper()) for i in range(n))/scale:.2e}")
print(f"  JX cW: ball vs point {cp(PB, PP):.3e};  H: ball vs point {cp(midM(Hb), midM(Hp)):.3e};  JX cW with ball JX but point cW-mid: {cp(midM(JXb * midM(cW)), PP):.3e}")
print(f"  (JX_ball - JX_pt) cW (mid col 05): {cp(midM((JXb - JXp) * cW), midM(JXp*0)):.3e}")
print(f"  H col 05: ball X + point VX vs point {cp(midM(Hm), midM(Hp)):.3e};  point X + ball VX vs point {cp(midM(Hq), midM(Hp)):.3e}")
for (j, k) in [(0, 4), (1, 4), (1, 5), (0, 1), (4, 5), (5, 5)]:
    cc = pidx[(j, k)]
    sc = max(float(abs(Hp[i, cc]).upper()) for i in range(n))
    print(f"  H col {(j,k)} ball vs point, relative to its own max|H|: {max(float(abs(midM(Hb)[i, cc] - midM(Hp)[i, cc]).upper()) for i in range(n)) / sc:.3e}")
sys.exit(0)
# FD over the same step from the box's own state
Vc = lo.var[0]
y0 = lo.c
N, tol = CM.NUM_N, CM.NUM_TOL
delta = arb("1e-22")
W55 = [cW[i, pidx[(5, 5)]] for i in range(n)]; W05 = [cW[i, col] for i in range(n)]
def seg(sg):
    e = acb(sg * delta); e2 = acb(sg * sg * delta * delta / 2)
    y = [mid(y0[i] + e * Vc[i, 5] + e2 * W55[i]) for i in range(n)]; y[nd] = y0[nd]
    V = acb_mat([[mid(Vc[i, 0] + e * W05[i])] for i in range(n)])
    t = t0; tb = t0 + h
    while t < tb:
        Ys, ctxs = CL.taylor_Y(s, leg, acb(t), y, N)
        cs = [Y.coeffs() for Y in Ys[:nd]]
        cmax = lambda k: max(float(abs(cc[k]).mid()) if k < len(cc) else 0.0 for cc in cs) + 1e-300
        ymax = max(1.0, max(float(abs(cc[0]).mid()) for cc in cs))
        hs = min(la.fpow(tol * ymax / cmax(N), 1.0 / N), la.fpow(tol * ymax / cmax(N - 1), 1.0 / (N - 1)), tb - t)
        Vk, A0 = CL.taylor_V_cols(s, ctxs, N, V, with_A0=True)
        hs = min(hs, CL.NUM_RATE / A0)
        wj = max(float(abs(V[i, 0]).mid()) for i in range(n)) + 1e-300
        for k in (N - 1, N):
            ck = max(float(abs(Vk[k][i, 0]).mid()) for i in range(n)) / wj + 1e-300
            hs = min(hs, la.fpow(tol / ck, 1.0 / k))
        g40 = 2.0 ** -40
        hs = min(max(int(hs / g40), 1) * g40, tb - t) if tb - t > 2 * g40 else tb - t
        ha = acb(hs)
        y = [mid(VI.evalpoly(Ys[i], ha, N)) for i in range(nd)] + y[nd:]
        Wn = Vk[N]
        for k in range(N - 1, -1, -1):
            Wn = Wn * ha + Vk[k]
        V = acb_mat([[mid(Wn[i, 0])] for i in range(n)])
        t += hs
        if tb - t < 1e-15: t = tb
    return [V[i, 0] for i in range(n)]
R = {sg: seg(sg) for sg in (1, -1, 2, -2)}
D1 = [(R[1][i] - R[-1][i]) / (2 * delta) for i in range(n)]
D2 = [(R[2][i] - R[-2][i]) / (4 * delta) for i in range(n)]
Rich = acb_mat([[(4 * D1[i] - D2[i]) / 3] for i in range(n)])
Bm = acb_mat([[Wb[i, col]] for i in range(n)]); Pm = acb_mat([[Wp[i, col]] for i in range(n)])
rl = lambda A, B: max(float(abs(A[i, 0] - B[i, 0]).upper()) for i in range(n)) / max(float(abs(B[i, 0]).upper()) for i in range(n))
print(f"t0 {t0:.6f} h {h:.4e} max|W05| {max(float(abs(Rich[i,0]).upper()) for i in range(n)):.3e}")
print(f"ball vs point  {rl(Bm, Pm):.3e}")
print(f"ball vs FD     {rl(Bm, Rich):.3e}")
print(f"point vs FD    {rl(Pm, Rich):.3e}")
print(f"FD +-1 vs +-2  {rl(acb_mat([[D1[i]] for i in range(n)]), acb_mat([[D2[i]] for i in range(n)])):.3e}")
Cm = acb_mat([[Bm[i,0]*(1+arb('5e-9'))] for i in range(n)])
print(f"control (ball x(1+5e-9)) vs FD {rl(Cm, Rich):.3e}")
