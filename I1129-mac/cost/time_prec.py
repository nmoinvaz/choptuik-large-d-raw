"""#1129, option (a) step 2: hp's horizon series time per coefficient pair in double-double, quad-double and octo-double lanes, from
horizon_s (the horizon block alone, no Taylor steps) at two ks: (t(ks2) - t(ks1)) / (pairs(ks2) - pairs(ks1)), so the
orders' fixed costs cancel. One thread, best of REPS. Usage: time_prec.py STATE.npz KS1 KS2 REPS"""
import sys
import time
import numpy as np
import mpmath as mp
sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
import form_s
from factored_check import kernel_report
from octo_corrector import load_o, o8

print("kernel", kernel_report(), flush=True)
z8, mt = load_o(sys.argv[1])
ks1, ks2, reps = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
with mp.workdps(60):
    D = mp.mpf(mt["D_str"])
z = [np.ascontiguousarray(p) for p in o8(z8)]


def t_of(ks, parts):
    s = form_s.make_solver_s(D, int(mt["M"]), mt["nodes"], kt=int(mt.get("kt", 36)), kc=int(mt["kc"]) if "kc" in mt
                             else 40, ks=ks, threads=1, kfreeze=mt["kfreeze"], segs=None, mob=float(mt["hmob"]))
    s.set_two_pi(int(mt.get("two_pi", 0)))
    zz = [np.ascontiguousarray(z[q]) for q in range(parts)]
    best = 1e300
    for _ in range(reps):
        t0 = time.perf_counter()
        s.horizon_s(zz, 0)
        best = min(best, time.perf_counter() - t0)
    return best


def pairs(K):
    return (K + 1) * (K + 2) // 2


print(f"D {mt['D_str']} M {mt['M']} a {mt['hmob']} ks {ks1}, {ks2}, best of {reps}, one thread", flush=True)
per = {}
for parts, name in ((2, "dd"), (4, "qd"), (8, "od")):
    t1, t2 = t_of(ks1, parts), t_of(ks2, parts)
    per[name] = (t2 - t1) / (pairs(ks2) - pairs(ks1))
    print(f"{name}: horizon_s {t1:.3f} s at ks {ks1}, {t2:.3f} s at ks {ks2}; per pair {per[name] * 1e9:.1f} ns "
          f"(all {mt['M']} harmonics and every bilinear term)", flush=True)
print(f"qd / dd per pair: {per['qd'] / per['dd']:.2f}; od / dd per pair: {per['od'] / per['dd']:.2f}", flush=True)
print("utc", time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()), flush=True)
