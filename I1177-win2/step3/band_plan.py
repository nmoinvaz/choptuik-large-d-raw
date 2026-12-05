"""#1177 step 3, desk: for every weak row of the band D 253-260 (delta_all.csv), the guess a form-S solve would start from (degree 2 in
1/n through the three nearest stored direct solves, as form_s_lastnode.py guess does) and its distance in Delta from the ladder fit's
prediction at that D (the same rule hp/i1087/predict.py uses, its central candidate; h its candidates' half range, s its propagated data error).
Also: leave-one-out of that guess on the stored direct solves, and the order of solves in batches so that every point has near seeds.

    python3 band_plan.py HPDIR RAW_LADDER_RECORDS OUT_PREFIX      (HPDIR/i1087/predict.py, flint and mpmath needed)
"""
import csv
import json
import math
import sys

HP, LADDER, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
BAND = (253.0, 260.0)
sys.path.insert(0, HP)
sys.path.insert(0, HP + "/i1087")
rows = list(csv.DictReader(open(HP + "/data/delta_all.csv", encoding="utf-8")))
band = [r for r in rows if BAND[0] <= float(r["D"]) <= BAND[1]]
weak = [r for r in band if r["err"] and float(r["err"]) > 1e-6]
targets = sorted(r["D"] for r in weak)
print(len(band), "rows in the band,", len(weak), "weak (err > 1e-6)", flush=True)

# the stored direct solves around the band (final Delta, from the records)
RAWREF = "D:/choptuik-i1169-raw-ref"
WIN2 = "C:/Users/nathan/Source/raw-i1177-win2/I1177-win2/rerun"
seeds_src = {250.0: RAWREF + "/I1098-mac-a/ladder_records/D250/direct_s.jsonl",
             255.05502977642467: RAWREF + "/I1177-mm5/D255.05502977642467/record.jsonl",
             258.06797467813294: RAWREF + "/I1177-mm5/D258.06797467813294/record.jsonl",
             259.0: WIN2 + "/D259.0/record.jsonl",
             259.89943950473935: RAWREF + "/I1177-mm5/D259.89943950473935/record.jsonl",
             259.903: WIN2 + "/D259.903/record.jsonl",
             263.0: RAWREF + "/I1087-mm5/D263/record.jsonl"}

import mpmath as mp  # noqa: E402
mp.mp.dps = 50
seeds = {}
for D, p in seeds_src.items():
    try:
        rec = [json.loads(l) for l in open(p) if l.strip()][-1]
    except FileNotFoundError:
        print("missing seed record", D, p)
        continue
    seeds[D] = mp.mpf(rec["Delta"])
print("seeds:", ", ".join(f"{d:g}" for d in sorted(seeds)), flush=True)

# the ladder fit's prediction at the targets
sys.argv = [sys.argv[0], LADDER, "--targets=" + ",".join(targets), "--seeds=2"]
import predict as P  # noqa: E402
import ladder_fit as LF  # noqa: E402
from flint import arb  # noqa: E402
pts = LF.full_points(P.FOLDERS)
L = sorted(pts)
ys = [LF.a(pts[d][0]) for d in L]
sig = [pts[d][1] for d in L]
O, OT = P.ops_all(L, [arb(1) / arb(x) for x in sig])
real = P.predict_real(L, ys, sig, O, OT)
pred = {}
for D in targets:
    r = real["at"][mp.nstr(mp.mpf(D), 10)]
    pred[D] = (mp.mpf(r["value"].mid().str(45, radius=False)), r["h"], r["s"])
print("predicted", len(pred), "targets", flush=True)


def guess(D, pool):
    """degree 2 in 1/n through the three pool seeds nearest in D (as the guess does: polyfit through exactly three points)"""
    near = sorted(pool, key=lambda s: abs(s - D))[:3]
    n = lambda d: 1 / (mp.mpf(d) - 2)
    xs = [n(s) for s in near]
    ys_ = [pool[s] for s in near]
    x = n(D)
    tot = mp.mpf(0)
    for i in range(3):
        li = mp.mpf(1)
        for j in range(3):
            if j != i:
                li *= (x - xs[j]) / (xs[i] - xs[j])
        tot += li * ys_[i]
    return tot, near


# leave-one-out on the stored direct solves: the guess against the solve's own Delta
loo = []
for s in sorted(seeds):
    pool = {k: v for k, v in seeds.items() if k != s}
    g, near = guess(s, pool)
    loo.append((s, float(g - seeds[s]), [round(x, 3) for x in sorted(near)]))
    print(f"LOO D {s:g}: guess from {[round(x, 3) for x in sorted(near)]} off the direct Delta by {float(g - seeds[s]):+.2e}", flush=True)

# batch 0: the guess from the seven stored solves; later batches: each batch's solved points join the pool
dist0 = {}
for D in targets:
    g, near = guess(float(D), seeds)
    dist0[D] = (float(g - pred[D][0]), near)

# the order: batches by nearest-seed gap, solving first the point that most reduces the largest remaining distance (greedy bisection)
pool = dict(seeds)
remaining = list(targets)
order = []
batch_size = 3
while remaining:
    cost = {D: abs(guess(float(D), pool)[0] - pred[D][0]) for D in remaining}
    pick = sorted(remaining, key=lambda D: -cost[D])[:batch_size]
    order.append([(D, float(cost[D])) for D in pick])
    for D in pick:
        pool[float(D)] = pred[D][0]            # stands for the solved point: the prediction is within 1e-19 of it
        remaining.remove(D)

json.dump(dict(targets=targets, dist0={D: dist0[D][0] for D in targets}, loo=loo, order=order,
               pred={D: [str(pred[D][0]), pred[D][1], pred[D][2]] for D in targets}), open(OUT + ".json", "w"), indent=1)
with open(OUT + ".csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["D", "err_row", "kind", "pred_Delta", "E_h", "E_s", "dist_from_stored_seeds", "nearest_seed_D"])
    em = {r["D"]: r for r in weak}
    for D in targets:
        w.writerow([D, em[D]["err"], em[D]["kind"], mp.nstr(pred[D][0], 30), f"{pred[D][1]:.2e}", f"{pred[D][2]:.2e}", f"{dist0[D][0]:.3e}",
                    f"{min(seeds, key=lambda s: abs(s - float(D))):.6g}"])
ds = sorted(abs(v[0]) for v in dist0.values())
print("distance from the stored seeds: median %.2e, 90%% %.2e, max %.2e" % (ds[len(ds) // 2], ds[int(0.9 * len(ds))], ds[-1]))
print("greedy order: %d batches of %d; largest distance by batch: %s" % (len(order), batch_size, ", ".join("%.1e" % b[0][1] for b in order[:12])))
