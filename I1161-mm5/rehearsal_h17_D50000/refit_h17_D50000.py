#!/usr/bin/env python3
"""Held-out hats at D 50000 for the h17 rehearsal (#1161): k 15 and k 17, each from the pool below D 50000, scored against the
stored D 50000 truth. Stored data only, one process; the pool, the pipeline and the truths are refit_d100000.py's (same code checkout).
  <python with mpmath, numpy> refit_h17_D50000.py <checkout of wip/i1161-score-mm5 at 06540ef8> <raw-repo root holding I1161-mac,
      I1098-dh610, I1098-mm5, I1146-mm5> <out dir> <refit_d100000.csv> [--mutate]
Writes refit_h17_D50000.csv in refit_d100000.csv's columns: the heldout k 15 row, equal to refit_d100000.csv's (checked), and the
new heldout k 17 row. The k 17 pool below D 50000 is the ladder (D <= 8000) alone: no released k 17 exists between D 8000 and D 50000,
so the hat extrapolates 6.25 times in D (the real D 100000 hat extrapolates 2 times, from D 50000). Truth: the #1146 h19 fix's
D 50000 state (h19 released), the value the refit's far row for k 17 used. --mutate flips the sign of b in that truth; the k 17
verdict must then read MISS, else exit 1."""
import csv
import os
import sys

code, raw, out, ref_csv = sys.argv[1:5]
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
t15, t17 = st(K50, 15), st(F50, 17)
if mutate:
    t17 = (t17[0], -t17[1])
r15 = dict(pool[15])
r15.update({32000: st(T32, 15), 50000: t15})
rows, verdict = [], {}


def show(kind, k, pl, Dt, truth):
    p = X.pipeline(pl, Dt)
    s = p["sel"]
    patch = X.cubic(allmp, k, Dt)
    te, pe = MF.rel(p["c"], truth), MF.rel(patch, truth)
    v = "HIT" if te <= p["eps"] else "WATCH" if te <= 3 * p["eps"] else "MISS"
    print(f"{kind:<8} k {k} D {Dt:>6}: pool top {max(pl)}  sel d{s['d']} m{s['m']}  eps_ho {mp.nstr(s['eps_ho'], 3)}  spread {mp.nstr(p['spread'], 3)}"
          f"  eps {mp.nstr(p['eps'], 3)}  patch vs hat {mp.nstr(MF.rel(patch, p['c']), 3)}  ERROR {mp.nstr(te, 3)} = {mp.nstr(te / p['eps'], 3)} eps"
          f"  patch error {mp.nstr(pe, 3)}  {v}")
    rows.append([kind, k, Dt, max(pl), s["d"], s["m"], mp.nstr(p["eps"], 6), mp.nstr(p["c"][0], 30), mp.nstr(p["c"][1], 30),
                 mp.nstr(MF.rel(patch, p["c"]), 6), mp.nstr(te, 6), mp.nstr(pe, 6)])
    verdict[k] = v


show("heldout", 15, {D: v for D, v in r15.items() if D < 50000}, 50000, t15)
r17 = dict(pool[17])
r17.pop(50000, None)
show("heldout", 17, r17, 50000, t17)
name = "refit_h17_D50000_mutate.csv" if mutate else "refit_h17_D50000.csv"
with open(os.path.join(out, name), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["kind", "k", "target_D", "pool_top_D", "sel_d", "sel_m", "eps", "a_hat_sqrt_n", "b_hat_sqrt_n", "patch_vs_hat", "truth_err", "patch_err"])
    w.writerows(rows)
old = [r for r in csv.reader(open(ref_csv)) if r[:3] == ["heldout", "15", "50000"]]
same = len(old) == 1 and [str(x) for x in rows[0]] == old[0]
print("k 15 row equals refit_d100000.csv's heldout D 50000 row:", "yes" if same else "NO")
print(f"k 17 held-out D 50000 from the pool at D <= {max(r17)}: {verdict[17]}")
ok = same and ((verdict[17] == "MISS") if mutate else True)
print("check:", "ok" if ok else "FAIL")
sys.exit(0 if ok else 1)
