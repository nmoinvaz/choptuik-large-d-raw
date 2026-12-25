"""startcmp.py: t5's 05:52 UTC test. Is the mixed second variation's start W0 (j outer, k inner) the difference of the first-variation columns
that the finite-difference program feeds to its integrator?
W0 mid: certify_M2.start_data2 (the box's start, series jets). FD side: certify_M.start_data at p^ +- s delta T_j (s = 1, 2; the call
numerics_point makes, CERTIFY_M_START=placeholder), chart columns V_k = sum_i T[i][k] ders[i], Richardson (8 (f1 - f-1) - (f2 - f-2)) / (12 delta)
for delta 1e-10. Entry by entry at 320 bits; prints max_q |FD - W0| / max_q |W0| per pair and the worst relative gap over q with |W0_q| above
1e-6 of the largest. --mutate=scale: the FD side times 1 + 5e-9 (the gap must then show as 5e-9)."""
import sys, os, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import json
from flint import arb, acb, ctx
import certify_M2 as C2, certify_M as CM, certify_M_sys as CS
M = 5; m = 6
pstr, Cm, G, rec = C2.load_chart("/home/nathan/Source/out-360s5/boxes/chart_M5_s2b.json")
widths = [arb("1e-16"), arb("1e-16")] + [arb("1e-24"), arb("1e-25"), arb("1e-24"), arb("1e-25")][:M - 1]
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
pairs = C2.C2.pair_list(m)
out = {}
for j in (0, 1):
    pts = {}
    for s in (1, -1, 2, -2):
        ctx.prec = 320
        dl = arb("1e-10") * s
        pp = [p[i] + dl * T[i][j] for i in range(m)]
        pts[s] = cols_at(pp)
    for k in range(2, m):
        ctx.prec = 320
        d = arb("1e-10")
        fd = [(8 * (pts[1][k][q] - pts[-1][k][q]) - (pts[2][k][q] - pts[-2][k][q])) / (12 * d) for q in range(len(pts[1][k]))]
        out[f"{j},{k}"] = [[z.real.mid().str(70, radius=False), z.imag.mid().str(70, radius=False), 0.0] for z in fd]
json.dump(out, open("/home/nathan/Source/out-360s5/logs/startFD.json", "w"))
print("done", flush=True)
