#!/usr/bin/env python3
"""Refit of the 1/n extrapolation for D 100000's tail starts (#1161), from stored states only. Stored-data, one process.
  <python with mpmath, numpy> refit_d100000.py <checkout of wip/i1161-score-mm5 at 06540ef8> <raw-repo checkout holding
      I1161-mac, I1098-dh610, I1098-mm5, I1146-mm5> <out dir> [--mutate]
Pool = extrap_tail.py's pool (ladder D <= 8000 and the moved far rows) with these released values over its rows:
k 15: D 32000 (release_ls_h15_D32000.0000.npz) and D 50000 (kstar_r's re-converged h15); k 17 and 19: D 50000 (the #1146 h19
fix's state, h19 released). Held-out checks: k 15 at D 50000 from the pool below it (with D 32000), at D 32000 from the pool
below it. The k 15 start is usable when its held-out error at D 50000 is a HIT and its stated eps at D 100000 is below the
break-even start error 2.05e-8 (I1161-mac/outers_saved.log, "D 100000: k 15"). Exit 1 when it is not usable, or, under --mutate
(sign of one b of D 32000's h15), when it still is."""
import csv
import os
import sys

code, raw, out = sys.argv[1:4]
mutate = "--mutate" in sys.argv
sys.path.insert(0, os.path.join(code, "hp"))
import mpmath as mp  # noqa: E402
import extrap_tail as X  # noqa: E402
import moved_flags as MF  # noqa: E402
import score_extrap_release as S  # noqa: E402

mp.mp.dps = 60
M = f"{raw}/I1161-mac"
pool, allmp = X.load_pool(f"{M}/harmonics_vs_D_k23.csv", f"{code}/hp/data/harmonics_vs_D.csv", f"{M}/moved_flags.csv")
st = lambda p, k: tuple(mp.mpf(x) for x in S.load_c(p, k)[0])
T32 = f"{raw}/I1098-dh610/ladder/D32000/tail/release_ls_h15_D32000.0000.npz"
K50 = f"{raw}/I1098-mm5/ladder/D50000/kstar_r/release_ls_h15_D50000.0000.npz"
F50 = f"{raw}/I1146-mm5/h19fix2/release_ls_h19_D50000.0000.npz"
new = {15: {32000: st(T32, 15), 50000: st(K50, 15)}, 17: {50000: st(F50, 17)}, 19: {50000: st(F50, 19)}}
if mutate:
    a, b = new[15][32000]
    new[15][32000] = (a, -b)
rows = []


def show(kind, k, pl, Dt, truth=None):
    p = X.pipeline(pl, Dt)
    s, r = p["sel"], p["run"]
    patch = X.cubic(allmp, k, Dt)
    te = None if truth is None else MF.rel(p["c"], truth)
    pe = None if truth is None else MF.rel(patch, truth)
    print(f"{kind:<8} k {k} D {Dt:>6}: pool top {max(pl)}  sel d{s['d']} m{s['m']} (runner-up d{r['d']} m{r['m']})  eps_ho {mp.nstr(s['eps_ho'], 3)}"
          f"  spread {mp.nstr(p['spread'], 3)}  eps {mp.nstr(p['eps'], 3)}  patch vs hat {mp.nstr(MF.rel(patch, p['c']), 3)}"
          + ("" if te is None else f"  ERROR {mp.nstr(te, 3)} = {mp.nstr(te / p['eps'], 3)} eps  patch error {mp.nstr(pe, 3)}"))
    rows.append([kind, k, Dt, max(pl), s["d"], s["m"], mp.nstr(p["eps"], 6), mp.nstr(p["c"][0], 30), mp.nstr(p["c"][1], 30),
                 mp.nstr(MF.rel(patch, p["c"]), 6), "" if te is None else mp.nstr(te, 6), "" if pe is None else mp.nstr(pe, 6)])
    return p, te


r15 = dict(pool[15])
r15.update(new[15])
_, e50 = show("heldout", 15, {D: v for D, v in r15.items() if D < 50000}, 50000, new[15][50000])
p50 = X.pipeline({D: v for D, v in r15.items() if D < 50000}, 50000)
show("heldout", 15, {D: v for D, v in pool[15].items() if D < 32000}, 32000, new[15][32000])
show("retro", 15, {D: v for D, v in pool[15].items() if D < 50000}, 50000, new[15][50000])
show("far", 15, r15, 100000)
r17 = dict(pool[17])
r17.update(new[17])
show("far", 17, r17, 100000)
r19 = dict(pool[19])
r19.update(new[19])
show("far", 19, r19, 100000)
with open(os.path.join(out, "refit_d100000_mutate.csv" if mutate else "refit_d100000.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["kind", "k", "target_D", "pool_top_D", "sel_d", "sel_m", "eps", "a_hat_sqrt_n", "b_hat_sqrt_n", "patch_vs_hat", "truth_err", "patch_err"])
    w.writerows(rows)
BE15 = mp.mpf("2.05e-8")
eps15 = mp.mpf(next(r[6] for r in rows if r[0] == "far" and r[1] == 15))
verdict = "HIT" if e50 <= p50["eps"] else "WATCH" if e50 <= 3 * p50["eps"] else "MISS"
print(f"k 15 held-out D 50000 from the pool below it: {verdict}")
usable = verdict == "HIT" and eps15 <= BE15
print(f"k 15 stated eps at D 100000 {mp.nstr(eps15, 3)} against the break-even {mp.nstr(BE15, 3)}: " + ("usable" if usable else "not usable"))
ok = usable != mutate
print("check:", "ok" if ok else ("FAIL: the mutated pool is still usable" if mutate else "FAIL: not usable"))
sys.exit(0 if ok else 1)
