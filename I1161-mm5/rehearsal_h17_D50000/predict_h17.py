#!/usr/bin/env python3
"""Predictions of the D 50000 h17 rehearsal (README.md), computed from stored files only, before the run (#1161).

    python3 -I predict_h17.py HP HATS.csv KSTAR_H15 KSTAR_H17 OLD_TAIL_jsonl REH1_STAGE15_jsonl [--mutate=truth17|scale]

HP is the code checkout's hp/ (moved_flags.py, patch_hats_check.py). KSTAR_H15 / KSTAR_H17 are the truth states of the refit
(I1098-mm5/ladder/D50000/kstar_r/release_ls_h15_D50000.0000.npz; I1146-mm5/h19fix2/release_ls_h19_D50000.0000.npz).
OLD_TAIL_jsonl is I1098-mm5/ladder/D50000/tail/release_ls.jsonl; REH1_STAGE15_jsonl is rehearsal_D50000/stage15/release_ls.jsonl.

Checks (exit 1 if one fails):
  C1  the hat's distance to each truth state, measured here (a linear solve at 160 digits, sharing nothing with the refit),
      equals the CSV's truth_err to 1e-4 relative;
  C2  the unscaled dh of h15 from that distance (truth_err x |c|, |c| unscaled) equals rehearsal 1's posted prediction
      4.81389e-20 to 1e-4 relative, which fixes the units of dh in the logs.
--mutate=truth17 flips the sign of b of the h17 truth (C1 must fail); --mutate=scale doubles |c| (C2 must fail).

Quantities, with the formulas written before the run:
  6a  the hat's error against k* h17: the CSV's truth_err, against eps (HIT <= eps, WATCH <= 3 eps, else MISS).
  6b  dh of stage 17's outer 0 (the log's "harmonic-17 step"): dh_truth = truth_err x |c17|, times r, the ratio of a stage's
      logged dh to the distance of its held value from the refit's truth. Three ratios are measured: h15 in the old tail
      (3.9002e-18 over patch_err x |c15|), h17 in the old tail (7.84887e-19 over patch_err x |c17|), h15 in rehearsal 1
      (4.22427e-20 over truth_err x |c15|). Central r is their median, the band their range.
  6c  the pending dDelta of stage 17's own step: |dDelta_full(17, outer 0) - dDelta_full(15, final)|. The old tail gives
      own_old = |-2.4896867e-25 - (-1.9925636e-25)| at dh_old = 7.84887e-19 (G17 = own_old / dh_old). The old tail's h15
      secants G15 = |dDelta| / dh (they attribute the whole pending to h15) fall with dh as dh^-p, p from outer 0
      (dh 3.9002e-18) and outer 1 (dh 3.0004e-19). Central: own_old x (dh / dh_old)^(1 - p). Band: from half the central
      (the p measured is a lower bound on a falling G) to G17 x 4.241 x dh_high (4.241 = rehearsal 1's small-dh secant
      6.00e-7 over the old outer 0's 1.41e-7, the largest ratio of two secants of one harmonic seen)."""
import csv
import json
import sys

import mpmath as mp
import numpy as np

args = [a for a in sys.argv[1:] if not a.startswith("--")]
flags = [a for a in sys.argv[1:] if a.startswith("--")]
hp, csv_path, k15_path, k17_path, old_path, reh_path = args[:6]
sys.path.insert(0, hp)
from moved_flags import rel  # noqa: E402
from patch_hats_check import basis, harmonics  # noqa: E402

mp.mp.dps = 160
mutate = next((f.split("=", 1)[1] for f in flags if f.startswith("--mutate=")), "")
ok = True


def scaled_ab(path, k):
    z = np.load(path)
    meta = json.loads(str(z["meta"]))
    M = int(meta["M"])
    th, A = basis(M)
    n = mp.mpf(meta["D_str"]) - 2
    a, b = harmonics(z, M, A)[k]
    s = mp.sqrt(n)
    return (a * s, b * s), n


rows = {int(r["k"]): r for r in csv.DictReader(open(csv_path)) if r["kind"] == "heldout" and r["target_D"] == "50000"}
info = {}
for k, path in ((15, k15_path), (17, k17_path)):
    r = rows[k]
    truth, n = scaled_ab(path, k)
    if mutate == "truth17" and k == 17:
        truth = (truth[0], -truth[1])
    hat = (mp.mpf(r["a_hat_sqrt_n"]), mp.mpf(r["b_hat_sqrt_n"]))
    c = mp.sqrt(truth[0] ** 2 + truth[1] ** 2) / mp.sqrt(n)
    if mutate == "scale":
        c *= 2
    te = rel(hat, truth)
    csv_te = mp.mpf(r["truth_err"])
    e1 = abs(te - csv_te) / csv_te
    ok &= e1 < 1e-4
    info[k] = dict(c=c, te=csv_te, eps=mp.mpf(r["eps"]), pe=mp.mpf(r["patch_err"]), dh=csv_te * c)
    print(f"C1 h{k}: hat vs k* here {mp.nstr(te, 6)}, CSV truth_err {r['truth_err']}, relative difference {mp.nstr(e1, 3)} "
          + ("ok" if e1 < 1e-4 else "FAIL"))
    print(f"   |c{k}| unscaled {mp.nstr(c, 7)}, truth_err x |c| = {mp.nstr(info[k]['dh'], 6)}, eps {r['eps']}, patch_err {r['patch_err']}")

e2 = abs(info[15]["dh"] - mp.mpf("4.81389e-20")) / mp.mpf("4.81389e-20")
ok &= e2 < 1e-4
print(f"C2 h15 dh from the CSV {mp.nstr(info[15]['dh'], 6)} against rehearsal 1's posted 4.81389e-20: {mp.nstr(e2, 3)} "
      + ("ok" if e2 < 1e-4 else "FAIL"))

old = [json.loads(l) for l in open(old_path)]
reh = [json.loads(l) for l in open(reh_path)]
get = lambda recs, h, o: next(x for x in recs if x.get("harm") == h and x.get("outer") == o)
o15_0, o15_1, o17_0 = get(old, 15, 0), get(old, 15, 1), get(old, 17, 0)
r15_rec = get(reh, 15, 0)
dh15_old, dh17_old, dh15_reh = o15_0["dh"], o17_0["dh"], r15_rec["dh"]
r_vals = [mp.mpf(dh15_old) / (info[15]["pe"] * info[15]["c"]), mp.mpf(dh17_old) / (info[17]["pe"] * info[17]["c"]),
          mp.mpf(dh15_reh) / (info[15]["te"] * info[15]["c"])]
rs = sorted(r_vals)
r_lo, r_mid, r_hi = rs[0], rs[1], rs[2]
print(f"ratios dh / (distance of the held value to k* x |c|): old h15 {mp.nstr(r_vals[0], 4)}, old h17 {mp.nstr(r_vals[1], 4)}, "
      f"rehearsal 1 h15 {mp.nstr(r_vals[2], 4)}; median {mp.nstr(r_mid, 4)}, range {mp.nstr(r_lo, 4)} to {mp.nstr(r_hi, 4)}")

t17 = info[17]["dh"]
dh_c, dh_lo, dh_hi = t17 * r_mid, t17 * r_lo, t17 * r_hi
# both pendings are negative; the step of stage 17 adds own = |full| - |carried|
own_old = abs(abs(mp.mpf(o17_0["dDelta_full"])) - abs(mp.mpf(o15_1["ddelta_floor"])))
G17 = own_old / mp.mpf(dh17_old)
g0 = abs(mp.mpf(o15_0["dDelta_full"])) / mp.mpf(dh15_old)
g1 = abs(mp.mpf(o15_1["dDelta_full"])) / mp.mpf(o15_1["dh"])
p = mp.log(g1 / g0) / mp.log(mp.mpf(o15_0["dh"]) / mp.mpf(o15_1["dh"]))
g_small = abs(mp.mpf(r15_rec["dDelta_full"])) / mp.mpf(dh15_reh)
ratio = g_small / g0
own_c = own_old * (dh_c / mp.mpf(dh17_old)) ** (1 - p)
own_lo = own_c / 2
own_hi = G17 * ratio * dh_hi
print(f"old tail: own pending of stage 17 {mp.nstr(own_old, 6)} at dh {dh17_old:.6g}: G17 = {mp.nstr(G17, 5)} per unit dh")
print(f"h15 secants (whole pending over dh): old outer 0 {mp.nstr(g0, 5)} at dh {dh15_old:.5g}, old outer 1 {mp.nstr(g1, 5)} at "
      f"dh {o15_1['dh']:.5g}, rehearsal 1 {mp.nstr(g_small, 5)} at dh {dh15_reh:.5g}; falling as dh^-{mp.nstr(p, 4)}; "
      f"small over large {mp.nstr(ratio, 4)}")
eps17 = info[17]["eps"]
te17 = info[17]["te"]
verdict = "HIT" if te17 <= eps17 else "WATCH" if te17 <= 3 * eps17 else "MISS"
print()
print(f"6a  hat vs k* h17 {mp.nstr(te17, 6)} = {mp.nstr(te17 / eps17, 4)} eps (eps {mp.nstr(eps17, 6)}): predicted {verdict}; "
      f"plain patch vs k* h17 {mp.nstr(info[17]['pe'], 6)} = {mp.nstr(info[17]['pe'] / eps17, 4)} eps; "
      f"hat error / patch error {mp.nstr(te17 / info[17]['pe'], 4)}")
print(f"6b  dh of stage 17 outer 0: central {mp.nstr(dh_c, 4)}, band {mp.nstr(dh_lo, 4)} to {mp.nstr(dh_hi, 4)}; "
      f"hat distance x |c17| {mp.nstr(t17, 5)}")
print(f"6c  own pending of stage 17 outer 0 (|dDelta_full(17, 0)| - |carried|): central {mp.nstr(own_c, 3)}, band "
      f"{mp.nstr(own_lo, 3)} to {mp.nstr(own_hi, 3)}; cap 1e-25: central {'below' if own_c <= 1e-25 else 'above'} it, band "
      f"{'straddles' if own_lo <= 1e-25 <= own_hi else 'does not straddle'} it")
print(f"15  dh of stage 15 outer 0: rehearsal 1's {dh15_reh:.6g} (same hat), band 15%; pending recorded, no bar (h17's hat shifts it)")
print("check: " + ("ok" if ok else "FAIL"))
sys.exit(0 if ok else 1)
