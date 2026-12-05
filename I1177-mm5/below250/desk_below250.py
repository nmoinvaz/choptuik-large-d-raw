#!/usr/bin/env python3
"""#1177 step 2, desk (no run): the pilots below D 250, their guesses' predicted distances and the bars of the first.

    python3 -I desk_below250.py RAW TABLE OUT [--mutate=var|seed|solved] [--solved=D:RECORD ...]

RAW is a checkout of the raw-data repository holding I1098-mac-a/ladder_records/D250, I1177-win2/pilot253,
I1177-win2/rerun, I1177-mm5 and I1087-mm5/D263. TABLE is hp/data/delta_all.csv of the code repository (main a6c12a59's
copy; its chain_fit rows are the reference). OUT.json and OUT.txt are written. Needs mpmath.

Predictor. The guess of ladder_new.sh (form_s_lastnode.py guess, --deg 2) is the degree-2 Lagrange interpolant in
x = 1/(D-2) through the three source states nearest in D. Delta is one of its unknowns, so the guess's Delta is that
interpolant of the sources' final Delta, and the guess's distance is it minus the point's final Delta.

Series. The same interpolant at degree 3 to 6 (4 to 7 points) through the stored direct solves (never a stand-in: its
row error times the weights, 1e3 at degree 5 and a step of 17, would swamp it) is an estimator of the
final Delta at a D outside their range; it is not part of the recipe. Its spread over degrees is a spread over fit
choices, not a bound.

Checks (exit 1 if one fails):
  A  the predictor reproduces, to 1e-3 relative, the guess distance that each stored pilot's jump.log recorded
     (its "start: ... Delta" line against the record's final Delta): D 253.068, 255.055, 258.068, 259.8994;
  B  the series from the pool above a stored solve reproduces it: D 250 to 1e-15 (degree 5, six seeds above),
     D 253.068 to 1e-15 (degree 4, five seeds above);
  C  the series at degree 5 agrees with every fit-spread row of the table between D 214.5 and 245.64 to within the row's err.
--solved=D:RECORD  adds a pilot's own solve (its record.jsonl, a path under RAW) to the stored direct solves, so that it is a guess
               source and a series point at its real Delta, and drops it from the pilots; written to a different OUT, the
               desk of the next pilots (desk_below250_p2.*), while the first desk's OUT stays as written before P1's run.
--mutate=var   takes x = 1/D instead of 1/(D-2): A must fail (the degree-2 guess is sensitive to the variable, 0.59 of its
               distance). B and C are expected to pass: at degree 4 to 5 the variable changes the series by under 1e-16, so
               they do not test the choice of variable.
--mutate=seed  adds 1e-12 to the Delta of the seed at D 259.0: B and C must fail (check P need not: its bar is 3 x the
               spread between degrees, which the bad seed widens along with the series' error).
--mutate=solved  adds 1e-13 to each --solved pilot's Delta (in the pool and in check P): P must fail, and A to C pass."""
import csv
import json
import re
import sys

import mpmath as mp

mp.mp.dps = 60
args = [a for a in sys.argv[1:] if not a.startswith("--")]
RAW, TABLE, OUT = args[:3]
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")
FAIL = []
LINES = []


def say(s=""):
    LINES.append(s)
    print(s, flush=True)


def check(name, ok, detail):
    say(f"check {name}: {'ok' if ok else 'FAIL'} ({detail})")
    if not ok:
        FAIL.append(name)


def last(p):
    return json.loads([l for l in open(f"{RAW}/{p}") if l.strip()][-1])


# stored direct solves (final Delta, err_sum); 259.903 is a rerun of 259.8994's neighbor 4e-3 above and is left out
SRC = {250.0: "I1098-mac-a/ladder_records/D250/direct_s.jsonl",
       253.06821491606533: "I1177-win2/pilot253/D253.06821491606533/record.jsonl",
       255.05502977642467: "I1177-mm5/D255.05502977642467/record.jsonl",
       258.06797467813294: "I1177-mm5/D258.06797467813294/record.jsonl",
       259.0: "I1177-win2/rerun/D259.0/record.jsonl",
       259.89943950473935: "I1177-mm5/D259.89943950473935/record.jsonl",
       263.0: "I1087-mm5/D263/record.jsonl"}
SOLVED = {float(a[9:].split(":", 1)[0]): a[9:].split(":", 1)[1] for a in sys.argv[1:] if a.startswith("--solved=")}
recs = {D: last(p) for D, p in SRC.items()}
seeds = {D: mp.mpf(r["Delta"]) for D, r in recs.items()}
errs = {D: float(r["err_sum"]) for D, r in recs.items()}
# checks A, B and C use the seven stored solves alone, as in the first desk; the pilots' section also uses the solved pilots
seeds_all = dict(seeds)
for D, p in SOLVED.items():
    r = last(p)
    seeds_all[D] = mp.mpf(r["Delta"])
    errs[D] = float(r["err_sum"])
    if MUT == "solved":
        seeds_all[D] += mp.mpf("1e-13")
if MUT == "seed":
    seeds[259.0] += mp.mpf("1e-12")
rows = {float(r["D"]): r for r in csv.DictReader(open(TABLE, encoding="utf-8"))}


def xv(d):
    return 1 / mp.mpf(d) if MUT == "var" else 1 / (mp.mpf(d) - 2)


def lag(D, pool, k):
    """degree k-1 interpolant at D through the k pool points nearest in D: (value, nearest D's, weights)"""
    near = sorted(pool, key=lambda s: abs(s - D))[:k]
    xs = [xv(s) for s in near]
    x = xv(D)
    tot, ws = mp.mpf(0), []
    for i in range(k):
        w = mp.mpf(1)
        for j in range(k):
            if j != i:
                w *= (x - xs[j]) / (xs[i] - xs[j])
        ws.append(w)
        tot += w * pool[near[i]]
    return tot, near, ws


say("# #1177 step 2 desk, below D 250 (desk_below250.py; mutate=%s)" % (MUT or "none"))
say(f"table {TABLE}: {len(rows)} rows")

# A: the predictor against the stored pilots' recorded guesses
say("\n## A. the guess's distance, predicted from the sources' final Delta, against the one the jump.log recorded")
STORE = {250.0: seeds[250.0], 300.0: mp.mpf(last("I1098-mac-a/ladder_records/D300/direct_s.jsonl")["Delta"]),
         360.0: mp.mpf(last("I1098-mac-a/ladder_records/D360/direct_s.jsonl")["Delta"])}
RUNS = [("I1177-win2/pilot253/D253.06821491606533", 253.06821491606533, [250.0, 255.05502977642467, 258.06797467813294]),
        ("I1177-mm5/D255.05502977642467", 255.05502977642467, [250.0, 300.0, 360.0]),
        ("I1177-mm5/D258.06797467813294", 258.06797467813294, [250.0, 300.0, 360.0]),
        ("I1177-mm5/D259.89943950473935", 259.89943950473935, [250.0, 300.0, 360.0])]
okA = True
say("| D | sources | predicted guess - final | recorded start - final | ratio |")
say("|---|---|---|---|---|")
for d, D, src in RUNS:
    pool = {s: (STORE[s] if s in STORE else seeds[s]) for s in src}
    g = lag(D, pool, 3)[0]
    start = next(mp.mpf(m.group(1)) for l in open(f"{RAW}/{d}/jump/jump.log")
                 if (m := re.match(r"\s+start: max \|F\| \S+, Delta (\S+)", l)))
    obs = start - seeds[D]
    pred = g - seeds[D]
    ratio = pred / obs
    okA &= abs(ratio - 1) < 1e-3
    say(f"| {D:.4f} | {', '.join(f'{s:g}' for s in src)} | {float(pred):+.4e} | {float(obs):+.4e} | {float(ratio):.5f} |")
check("A", okA, "ratio within 1e-3 of 1 at all four stored pilots")

# B: the series, planted on the stored solves
say("\n## B. the series, planted: a stored solve predicted from the solves above it (nearest k points, degree k-1)")
say("| target D | pool above | step | degree 2 | degree 3 | degree 4 | degree 5 |")
say("|---|---|---|---|---|---|---|")
res = {}
for tgt in (250.0, 253.06821491606533):
    for gap in (0.5, 3.5, 6.0, 9.5):
        pool = {k: v for k, v in seeds.items() if k > tgt + gap}
        if len(pool) < 4:
            continue
        cells = []
        for k in (3, 4, 5, 6):
            if k <= len(pool):
                e = lag(tgt, pool, k)[0] - seeds[tgt]
                res[(tgt, gap, k - 1)] = abs(float(e))
                cells.append(f"{float(e):+.2e}")
            else:
                cells.append("-")
        say(f"| {tgt:.3f} | {len(pool)} | {min(pool) - tgt:.2f} | " + " | ".join(cells) + " |")
okB = res[(250.0, 0.5, 5)] < 1e-15 and res[(253.06821491606533, 0.5, 4)] < 1e-15
check("B", okB, f"D 250 degree 5: {res[(250.0, 0.5, 5)]:.1e}, D 253.068 degree 4: {res[(253.06821491606533, 0.5, 4)]:.1e}, bars 1e-15")

# C: the series against the table's rows
say("\n## C. the series (degree 5, six nearest stored solves) against the table's fit-spread rows")
okC = True
worst = 0.0
say("| D | row err | row kind | series - row | / err |")
say("|---|---|---|---|---|")
for D in sorted(rows):
    r = rows[D]
    if 214.4 <= D <= 245.7 and r["kind"] == "chain_fit" and r["err_kind"].startswith("fits"):
        e = float(r["err"])
        dv = float(lag(D, seeds, 6)[0] - mp.mpf(r["Delta"]))
        okC &= abs(dv) <= e
        worst = max(worst, abs(dv) / e)
        if D in (214.5, 215.13125, 216.13125, 220.13125, 225.13125, 228.13125, 230.13125, 236.13125, 240.5058837890625,
                 243.6366177558899, 244.6366177558899, 245.1366177558899, 245.6366177558899):
            say(f"| {D:.5f} | {e:.1e} | {r['err_kind']} | {dv:+.3e} | {abs(dv) / e:.2f} |")
check("C", okC, f"worst |series - row| / err {worst:.2f} over the rows between D 214.5 and 245.64")

# P: each solved pilot against the series from the seven stored solves, with the bar the first desk wrote for it
for D, p in SOLVED.items():
    s4, s5 = (lag(D, seeds, k)[0] for k in (5, 6))
    _, nr, w6 = lag(D, seeds, 6)
    bar = 3 * abs(float(s5 - s4)) + sum(abs(float(w)) * errs[n] for w, n in zip(w6, nr))
    dv = abs(float(seeds_all[D] - s5))
    check(f"P{D:g}", dv <= bar, f"solved pilot D {D!r}: |direct - series| {dv:.2e} vs the bar {bar:.2e}")

# the pilots
PILOTS = [(245.6366177558899, "fits d10 interp"), (228.13125, "fits d6"), (216.13125, "fits d6")]
say("\n## D. the pilots: seeds, the guess's predicted distance, the series, the bars")
pool = dict(seeds_all)
plan = []
for i, (D, kind) in enumerate(PILOTS, 1):
    if D in SOLVED:
        say(f"\npilot {i}: D {D!r} is solved, in the pool at its real Delta")
        continue
    r = rows[D]
    row = mp.mpf(r["Delta"])
    g, near, w3 = lag(D, pool, 3)
    s4, s5, s6 = (lag(D, seeds_all, k)[0] for k in (5, 6, 7))  # stored solves only: a stand-in's error is amplified by the weights
    _, near6, w6 = lag(D, seeds_all, 6)
    prop = sum(abs(float(w)) * errs.get(n, 1.4e-20) for w, n in zip(w6, near6))
    d_row = float(g - row)
    d_ser = float(g - s5)
    b1s = 3 * abs(float(s5 - s4)) + prop
    p = dict(pilot=i, D=D, row_kind=r["err_kind"], row_Delta=r["Delta"], row_err=float(r["err"]), sources=sorted(near),
             guess_Delta=mp.nstr(g, 30), dist_vs_row=d_row, dist_vs_series=d_ser, limit10=10 * abs(d_row),
             series5=mp.nstr(s5, 30), s5_minus_s4=float(s5 - s4), s6_minus_s5=float(s6 - s5), series_minus_row=float(s5 - row),
             prop_err=prop, B1_bar=float(r["err"]), B1s_bar=b1s, B3_bar=1e-19 if SOLVED else 3e-20)
    plan.append(p)
    say(f"\npilot {i}: D {D!r}, row {r['err_kind']}, Delta {r['Delta'][:30]}, err {r['err']}")
    say(f"  guess sources (M 32 states): {', '.join(f'{s:g}' for s in sorted(near))}" +
        ("" if i == 1 else "; earlier pilots enter at their row's Delta until solved"))
    say(f"  guess Delta {mp.nstr(g, 25)}; predicted distance: guess - row {d_row:+.3e}, guess - series {d_ser:+.3e}; "
        f"stop if the recorded guess is off the jump's Delta by more than {10 * abs(d_row):.2e} (10 x)")
    say(f"  guess weights {', '.join(f'{float(w):+.2f}' for w in w3)} on the sources above; an h13 state's own Delta differs from its "
        f"record's final Delta by about 1e-16 (P1, D 253.068: +9.6e-17, +9.2e-17, measured), so the guess moves by <= {max(abs(float(w)) for w in w3) * 1e-16:.1e}")
    say(f"  series (degree 5 of the nearest six): {mp.nstr(s5, 25)}; degree 5 - 4 {float(s5 - s4):+.2e}, degree 6 - 5 {float(s6 - s5):+.2e}; "
        f"series - row {float(s5 - row):+.3e} = {abs(float(s5 - row)) / float(r['err']):.2f} of the row's err")
    say(f"  bars: B1 |direct - row| <= {float(r['err']):.1e}; B1s |direct - series| <= 3 |degree 5 - 4| + sum |w| err_seed = {b1s:.2e} "
        f"(seed error carried {prop:.1e}); B3 err_sum <= {p['B3_bar']:.0e}")
    pool[D] = row

# E: running pilots 2 and 3 together. P3's guess needs P2's M 32 state as a source: without it the three nearest states are
# P1's, D 250's and D 253.068's, and the guess is farther than the largest distance the recipe has converged
say("\n## E. pilot 3's guess with and without pilot 2's state as a source (the rows' Delta standing in for unsolved pilots)")
seeds_nop2 = dict(seeds_all)
seeds_nop2.setdefault(PILOTS[0][0], mp.mpf(rows[PILOTS[0][0]]["Delta"]))
for label, pl in (("with pilot 2", {**seeds_nop2, PILOTS[1][0]: mp.mpf(rows[PILOTS[1][0]]["Delta"])}), ("without pilot 2", seeds_nop2)):
    g3, near3, _ = lag(PILOTS[2][0], pl, 3)
    say(f"  {label}: sources {', '.join(f'{x:g}' for x in sorted(near3))}; guess - row {float(g3 - mp.mpf(rows[PILOTS[2][0]]['Delta'])):+.3e}")
say("  the largest guess distance converged so far is 3.0e-8 (D 259.8994)")

say("\nchecks failed: " + (", ".join(FAIL) or "none"))
json.dump(dict(mutate=MUT, failed=FAIL, plan=plan, B_planted={f"{k[0]:g}/{k[1]}/{k[2]}": v for k, v in res.items()}),
          open(OUT + ".json", "w"), indent=1)
open(OUT + ".txt", "w").write("\n".join(LINES) + "\n")
sys.exit(1 if FAIL else 0)
