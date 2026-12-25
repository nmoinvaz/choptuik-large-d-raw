"""step1_centre.py: ray step 1 of the C2 box from its start centre: box centre, N = 28 polynomial alone, order-60 Taylor step; remainder midpoint and radius."""
import sys, os
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
from flint import acb, arb, ctx
import certify_M as CM, certify_M_sys as CS, certify_M_lohner as CL, certify_M2 as M2, certify_M2_lohner as C2, validated_int as VI
chart, h_ = "/home/nathan/Source/out-360s5/boxes/chart_M5_s2b.json", "1e-16"
ws = ["1e-24", "1e-25"]
M = 5
pstr, Cm, G, rec = M2.load_chart(chart)
widths = [arb(h_), arb(h_)] + [arb(ws[(i // 2) % len(ws)]) for i in range(M - 1)]
s = CS.SysM(M)
vals, cols, wcol, W0cols, info = M2.start_data2(M, pstr, Cm, G, widths)
ctx.prec = CM.PREC
p = CM.exact_p(pstr); ctx.prec = CM.PREC
pdx = [acb(arb(0, wd)) for wd in widths]
NT, NJ = CM.orders(M)
lo = C2.start_set2(s, vals, CS.W0() * p[1], cols, wcol, W0cols, pdx, NT, NJ)
c0 = list(lo.c)
leg = CS.legs_for(CM.path_for(M))[0]
calls = []
orig = CL.taylor_Y
def wrap(*a, **k):
    r = orig(*a, **k); calls.append((a, r)); return r
CL.taylor_Y = wrap
h = float.fromhex("0x1.0000a2b0b4a4ep-13") if False else 0.0001250002533197403
ok = lo.step(leg, 0.0, h)
CL.taylor_Y = orig
print("step ok", ok, "calls", len(calls), flush=True)
nd, N = s.nd, lo.N
hh = acb(h)
Yc = calls[0][1][0]; Yr = calls[1][1][0]
rem = [hh ** (N + 1) * VI.coef(Yr[i], N + 1) for i in range(nd)]
poly = [VI.evalpoly(Yc[i], hh, N) for i in range(nd)]
box = [lo.c[i] for i in range(nd)]
ctx.prec = CM.PREC
Y60, _ = orig(s, leg, acb(0.0), c0, 60)
tr = [VI.evalpoly(Y60[i], hh, 60) for i in range(nd)]
mx = max(float(abs(x).mid()) for x in tr)
f = lambda a, b: max(float(abs(a[i] - b[i]).mid()) for i in range(nd)) / mx
print(f"max|y| {mx:.3e}; h {h}")
print(f"box centre vs truth(60)      {f(box, tr):.3e}")
print(f"poly N={N} alone vs truth    {f(poly, tr):.3e}")
print(f"remainder midpoint (max)     {max(float(abs(r).mid()) for r in rem)/mx:.3e}  radius {max(float(abs(r).rad()) for r in rem)/mx:.3e}")
print(f"truth(60) vs truth(30)       {f(tr, [VI.evalpoly(Y60[i], hh, 30) for i in range(nd)]):.3e}")
print(f"truth(60) vs truth(40)       {f(tr, [VI.evalpoly(Y60[i], hh, 40) for i in range(nd)]):.3e}")
