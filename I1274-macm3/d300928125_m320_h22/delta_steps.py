import sys, json
import numpy as np
import mpmath as mp
# usage: python -I delta_steps.py STATE0.npz STATE1.npz [STATE2.npz ...]
# t5's m477 table: Delta before the first Newton step and after each saved state, dDelta per step, |F| and max|dz| per step.
# Delta is the last entry of z, the double-double zh[-1] + zl[-1], summed exactly (50 digits). Each later state's meta
# carries rii.F_newton and rii.dDelta (the update's own float sum): the exact difference of the Delta entries must agree
# with the sum of that state's dDelta entries since the previous state to 2e-31 + 1e-6 relative, else exit 1.
mp.mp.dps = 50
def load(p):
    d = np.load(p, allow_pickle=True)
    return d["zh"], d["zl"], json.loads(str(d["meta"]))
zh0, zl0, m0 = load(sys.argv[1])
D0 = mp.mpf(float(zh0[-1])) + mp.mpf(float(zl0[-1]))
print("state 0: Delta %s  (zh %r, zl %r)" % (mp.nstr(D0, 34), float(zh0[-1]), float(zl0[-1])))
prev, Dp, used, bad = (zh0, zl0), D0, 0, 0
for k, p in enumerate(sys.argv[2:], 1):
    zh, zl, m = load(p)
    r = m["rii"]
    nd = len(r["dDelta"])
    D = mp.mpf(float(zh[-1])) + mp.mpf(float(zl[-1]))
    dD = D - Dp
    want = sum(r["dDelta"][used:nd])
    ok = abs(dD - want) <= mp.mpf("2e-31") + mp.mpf("1e-6") * abs(want) and nd > used
    dz = (zh - prev[0]) + (zl - prev[1])
    F = r["F_newton"]
    print("state %d (%s): Delta %s; Delta change %s (meta dDelta of steps %d..%d: %s) %s" % (
        k, p.split("/")[-1], mp.nstr(D, 34), mp.nstr(dD, 6), used + 1, nd, mp.nstr(mp.mpf(want), 6), "ok" if ok else "MISMATCH"))
    print("         |F| after step %d: %.3e (before %.3e); max|dz| over steps %d..%d: %.3e" % (
        nd, F[nd], F[used], used + 1, nd, np.abs(dz).max()))
    bad += not ok
    prev, Dp, used = (zh, zl), D, nd
if len(sys.argv) > 2:
    print("total Delta change %s" % mp.nstr(Dp - D0, 6))
sys.exit(1 if bad else 0)
