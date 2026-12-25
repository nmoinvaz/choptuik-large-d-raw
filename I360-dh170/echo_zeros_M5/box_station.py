"""box_station.py CHART H W3,W5 NSTEPS OUT.ckpt: the C2 box run (certify_M2.box2_run's start, same orders from the env) stopped after NSTEPS
total steps; the state is written by the checkpoint at the top of the loop (CKPT_SEC -1), so OUT.ckpt holds the exact sets and t."""
import sys, os, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
from flint import acb, arb, ctx
import certify_M as CM, certify_M_sys as CS, certify_M_lohner as CL, certify_M2 as M2, certify_M2_lohner as C2
chart, h, ws, nst, out = sys.argv[1], sys.argv[2], sys.argv[3].split(","), int(sys.argv[4]), sys.argv[5]
M = 5
pstr, Cm, G, rec = M2.load_chart(chart)
widths = [arb(h), arb(h)] + [arb(ws[(i // 2) % len(ws)]) for i in range(M - 1)]
s = CS.SysM(M)
vals, cols, wcol, W0cols, info = M2.start_data2(M, pstr, Cm, G, widths)
ctx.prec = CM.PREC
p = CM.exact_p(pstr)
ctx.prec = CM.PREC
pdx = [acb(arb(0, wd)) for wd in widths]
NT, NJ = CM.orders(M)
lo = C2.start_set2(s, vals, CS.W0() * p[1], cols, wcol, W0cols, pdx, NT, NJ)
lo.max_steps = nst
CL.CKPT_SEC = -1.0
try:
    C2.integrate2(lo, CM.path_for(M), ckpt=out, key="station")
except CL.PilotStop as e:
    print("stopped", e, "orders", NT, NJ, "total_steps", lo.total_steps)
d = json.load(open(out))
print("ckpt leg", d["leg"], "t", float.fromhex(d["t"]), "steps_leg", d["steps_leg"], "total", d["total_steps"])
