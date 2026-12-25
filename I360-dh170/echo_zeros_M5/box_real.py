"""box_real.py CKPT_C OUT_PREFIX STEP...: resume the C2 box at the arc end (an order-22 checkpoint at leg 2, t 0) and integrate the real leg,
saving the exact sets after STEP steps of the leg to OUT_PREFIX_s<STEP>.ckpt; stops after the largest STEP (the loop runs the C2 run() as the box run does)."""
import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
from flint import ctx
import certify_M as CM, certify_M_sys as CS, certify_M_lohner as CL, certify_M2_lohner as C2
ctx.prec = CM.PREC
d = json.load(open(sys.argv[1])); pre = sys.argv[2]; steps = sorted(int(x) for x in sys.argv[3:])
assert d["leg"] == 2 and float.fromhex(d["t"]) == 0.0
c, Q, q, var, w2, pdx = C2.load2(d["sets"])
NT, NJ = CM.orders(5)
print("orders", NT, NJ, flush=True)
lo = C2.LohnerM2(CS.SysM(5), c, Q, q, NT, var, w2, pdx, NJ)
lo.total_steps = d["total_steps"]
leg = CS.legs_for(CM.path_for(5))[2]
CL.CKPT_SEC = -1.0
done = set()
def cb(t, h, nst):
    if nst in steps and nst not in done:
        done.add(nst)
        C2.save_ckpt2(f"{pre}_s{nst}.ckpt", "station", lo, 2, t, h, [], nst)
        print("saved step", nst, "t", t, flush=True)
    if nst >= steps[-1]:
        raise SystemExit(0)
lo.run(leg, float.fromhex(d["h"]), t_start=0.0, steps_start=0, ckpt=cb)
