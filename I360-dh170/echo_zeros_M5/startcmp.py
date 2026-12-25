"""startcmp.py: t5's 05:52 UTC test. Is the mixed second variation's start W0 (j outer, k inner) the difference of the first-variation columns
that the finite-difference program feeds to its integrator?
W0 mid: certify_M2.start_data2 (the box's start, series jets). FD side: certify_M.start_data at p^ +- s delta T_j (s = 1, 2; the call
numerics_point makes, CERTIFY_M_START=placeholder), chart columns V_k = sum_i T[i][k] ders[i], Richardson (8 (f1 - f-1) - (f2 - f-2)) / (12 delta)
for delta 1e-10. Entry by entry at 320 bits; prints max_q |FD - W0| / max_q |W0| per pair and the worst relative gap over q with |W0_q| above
1e-6 of the largest. --mutate=scale: the FD side times 1 + 5e-9 (the gap must then show as 5e-9)."""
import sys, os, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
from flint import arb, acb, ctx
import certify_M2 as C2, certify_M as CM, certify_M_sys as CS
M = 5; m = 6
pstr, Cm, G, rec = C2.load_chart("/home/nathan/Source/out-360s5/boxes/chart_M5_s2b.json")
widths = [arb("1e-16"), arb("1e-16")] + [arb("1e-24"), arb("1e-25"), arb("1e-24"), arb("1e-25")][:M - 1]
vals, cols, wcol, W0cols, info = C2.start_data2(M, pstr, Cm, G, widths)
print("W0 start: N", info["N"], flush=True)
ctx.prec = 320
T = CM.T_matrix(Cm, M)
p = CM.exact_p(pstr)
pairs = C2.C2.pair_list(m)
os.environ["CERTIFY_M_START"] = "placeholder"
def cols_at(pp):
    ctx.prec = 320
    dirs = [[arb(1) if i == k else arb(0) for i in range(m)] for k in range(m)]
    v, c, _, inf = CM.start_data(M, pp, dirs)
    ctx.prec = 320
    V = [[sum((acb(T[i][k]) * c[i][q] for i in range(m)), acb(0)) for q in range(len(v))] for k in range(m)]
    return V
res = {}
for j in (0, 1):
    pts = {}
    for s in (1, -1, 2, -2):
        ctx.prec = 320
        dl = arb("1e-10") * s
        pp = [p[i] + dl * T[i][j] for i in range(m)]
        pts[s] = cols_at(pp)
        print(f"  start_data at j = {j} s = {s:+d} done", flush=True)
    for k in range(2, m):
        ctx.prec = 320
        d = arb("1e-10")
        fd = [(8 * (pts[1][k][q] - pts[-1][k][q]) - (pts[2][k][q] - pts[-2][k][q])) / (12 * d) for q in range(len(pts[1][k]))]
        w0 = [x for x in W0cols[pairs.index((j, k))]]
        w0 = [x for x in W0cols[pairs.index((j, k))]]
        bigw = max(abs(float(z.real.mid())) for z in w0)
        for name, sc in (("real", arb(1)), ("planted 5e-9", arb(1) + arb("5e-9"))):
            ctx.prec = 320
            gap = max(float(abs((fd[q] * sc - w0[q]).real).mid()) for q in range(len(w0))) / bigw
            rel = max(float(abs((fd[q] * sc - w0[q]).real).mid() / abs(w0[q].real).mid()) for q in range(len(w0))
                      if abs(float(w0[q].real.mid())) > 1e-6 * bigw)
            res[f"{j},{k},{name}"] = (gap, rel)
            print(f"pair ({j},{k}) [{name}]: max_q |FD - W0| / max|W0| = {gap:.2e}   worst relative over q (|W0_q| > 1e-6 max) = {rel:.2e}   max|W0| {bigw:.3e}", flush=True)
json.dump(res, open("/home/nathan/Source/out-360s5/logs/startcmp_result%s.json" % "", "w"))
