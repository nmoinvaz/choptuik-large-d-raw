# I1274-dh170: gamma by residual inverse iteration on the tilted state at D 3.04 (M 320)

Machine: dh170 (Fedora, 8 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274

Code: worktree `~/Source/choptuik-1274` at 0aa61ad79 (branch feat/tilt-inward), `hp/i1274/rii.py`. Build: hp release,
low-memory recipe (LTO off, 16 codegen units, target-cpu native, 6 jobs), venv `~/Source/venv-1274`, python 3.14.

## Inputs (not stored here; extracted with `git show origin/main:<path>`, raw main 3a18adbec)

| state | raw path | sha256 |
|---|---|---|
| pilot (D 3.044375, tau-mapped M' 128, untilted) | `I1072-dh370/states3/tmap_tmap_lowDhm_x0.000157-0.975_D3.0444_M384_L0.4_M160_s1.9635_L0.4_M128_s1.9635.npz` | a69e5705f4d6c51af092c43d5ec97c397dc7746c8ad78f566b3c867d17213e8e |
| main (D 3.04, M 320, tilted chart of i1153/pilot.py) | `I1153-dh610/pilot/p5s_D3.0400_M320.npz` | 42028a2d01ae1c8a892fdab561ee6d972ca3049d2d78bb00d06b7708255b73fd |

## Contents

- `pilot/`: control through the same path (sigma 6.3318).
- `main/`: chart check, its control, and the M 320 run.
- `desk/forecast.md`: forecasts written before the main run, scored after.

## Results

| run | lam | gamma = 1/lam | steps | factor s | peak RSS |
|---|---|---|---|---|---|
| pilot, D 3.044375, M' 128 (sigma 6.3318) | 6.3317291479938918259 | 0.15793474051505095949 | 3 | 952 | not measured |
| main, D 3.04, M 320 tilted (sigma 6.45) | 6.5129236738517283914 | 0.15354087504738133256 | 8 | 21676 (whole run 22699 s) | 13.49 GB |

Main row: last |dlam| 1.695e-13 (bar 1e-13 |lam| = 6.5e-13: pass); max|M(lam) x|/max|x| 1.93e-16 (bar 1e-15: pass);
lam - sigma = 0.063 (guard 0.5: pass). Chart check |F| 2.0e-25 (`chart pilot rebuilt`), control |F| 1.8e-9.

Files: `pilot/rii_m128` (rows), `main/rii_m320` (rows), `main/run.log`, `main/time.log` (`/usr/bin/time -v`),
`main/check*.log`, `desk/forecast.md` (forecasts and their scores), `desk/phase.log` (time RSS passed 10 GB).
Run: `HP_DENSE_M_MAX=320 timeout 48h nice -n 10 python i1274/rii.py ... --sigma 6.45 --tilt --threads 8 --max_it 16`.

Cross-check with mm5's block-storage run of the same state (`--storage block`, code 65bdff00, issue comment 7648915859
and 7650535573): lam 6.512923673851728379051 against 6.5129236738517283914 here, a difference of 1.2e-17 (relative
1.9e-18). The two differ in storage and machine.

## Jobs 1-4 (D 3.028 and D 3.024, M 384 and M 320): stopped at the chart check

Code: worktree at 65bdff00 (hp rebuilt, venv-1274, 14:25-14:40 UTC 12 Dec). Every state's check and its `--mutate=chart`
control stop before any |F| with the same message (`d3028_m384/`, `d3028_m320/`, `d3024_m384/`, `d3024_m320/`, files
`check.log`, `check_mut.log`):

    File "hp/i1274/rii.py", line 191, in main
      b = next(i for i in range(len(nodes) - 1) if (nodes[i], nodes[i + 1]) == TD.VALLEY)
    StopIteration

The states' nodes hold 0.005, 0.02 where rii.py looks for the valley (0.01, 0.02). Chart not changed.

| state | raw path | sha256 |
|---|---|---|
| D 3.028 M 384 | I1153-macm3/rn/rn384_D3.0280_M384.npz | 81e2ec30aa24a1fd24b693b2f4e635df7c23ca9271f63a39972619c0da831953 |
| D 3.028 M 320 | I1153-dh610/march/mq_D3.0280_M320.npz | 82f45d4457001f03179cb2283d014f6702edb8fe4f06bc934f4e7f0d8710c90b |
| D 3.024 M 384 | I1153-macm3/rn/rn384_D3.0240_M384.npz | a309965a4e200c896de9091a1aefc38c43d5c1db1c72a792e85e28d80bd84dcb |
| D 3.024 M 320 | I1153-dh610/march/mqr_D3.0240_M320.npz | 9596fc7019254b0375ab57db6431e6263a0f5d4d5ef32a47b4ec2894163e555a |

## Designed-chart jobs 1-4 (v2/), code 8259d1c46

`v2/<job>/`: `control.log` (`--mutate=chart`, check only), `rii` (rows), `run.log`, `time.log`, `<job>_newton.npz`
(`--save`). Driver: one job at a time, `--tilt --storage block --max_it 16 --newton 1 --compare --save --threads 8`
under `timeout 48h`; sigma from ln lam linear in ln(D - 3) through the two nearest posted lams (job 2 and job 4 use
the M 384 lam of the same D). Forecasts: `desk/forecast_designed.md`. Job 1's first check on 65bdff00+f73f0013 read
|F| 2.076e-13 before the Newton step (bar 1e-13); that run was stopped to add `--save`.

### Job 1 result (D 3.028 M 384, v2/d3028_m384/), DONE 17:17 UTC 13 Dec

| item | value |
|---|---|
| chart check | designed chart, \|F\| 2.076e-13 (inward layout) |
| Newton step 1 | \|F\| 2.076e-13 -> 3.138e-23, dDelta +2.542e-17, 16418 s |
| factor of M(sigma 7.158752), block | 65735 s (18.3 h), sign +0, pivots 4.07e-05..2.53e+02 |
| iteration | 7 steps (439, 374, 311, 310, 248, 247, 250 s), last change -3.067e-15, correction 8.9e-18 |
| lam | 7.1418756500624971889 |
| gamma = 1/lam | 0.14001923990251065084 |
| max\|M(lam) x\|/max\|x\| | 3.147e-20 |
| guard \|lam - sigma\| | 0.0169 (bar 0.5) |
| compare (iteration at the pre-Newton state, same factors) | lam 7.1418756500624983567 in 3 steps; lam(after) - lam(before) -1.168e-15 (gamma +2.289e-17) |
| whole run | 85201 s in the log; wall 23:40:01; peak RSS 3.97 GB; 765% cpu; exit 0 |

Bars: control `--mutate=chart` fired, \|F\| 2.639e-08 against the 1e-10 bar (`v2/d3028_m384/control.log`); Newton step below 1e-20; residual below 1e-15;
last \|dlam\| 3.1e-15 against 1e-13 \|lam\| = 7.1e-13; guard passed. Saved state `d3028_m384_newton.npz`.
Chain stopped by `i1274stopper1` at 17:17:28 after "job1 lam"; job 2's control had started 2 s earlier and was killed
(its partial control.log was moved aside, not kept).

Forecast scored: factor 65735 s against 36000 (25000-60000): MISSED, 1.8x the forecast and 1.1x the top of the
range. Peak RSS 3.97 GB against 4.5 (3-7): in range. Steps 7 against 6 (4-10): in range. lam 7.1419 against
7.17 (7.05-7.35): in range, 0.4% low. The cause of the miss is not measured: the forecast scaled the dense D 3.04 run (21676 s, M 320) and mm5's block
M 384 to M 320 ratio, and neither was run on this plan at M 384.

### Job 2 result (D 3.028 M 320, v2/d3028_m320/), DONE 09:29 UTC 14 Dec

| item | value |
|---|---|
| chart check | designed chart, \|F\| 3.198e-14 (bar 1e-13) |
| Newton step 1 | \|F\| 3.198e-14 -> 1.836e-24, dDelta +1.885e-16, 10221 s |
| factor of M(sigma 7.14187565006249718893313, job 1's lam), block | 40646 s (11.3 h), sign +0, pivots 4.58e-05..2.30e+02 |
| iteration | 3 steps (1028.5, 1043.7, 838.4 s), last change +3.153e-23, correction 7.9e-24 |
| lam | 7.1418757139560153933 |
| gamma = 1/lam | 0.14001923864985347617 |
| max\|M(lam) x\|/max\|x\| | 2.755e-33 |
| guard \|lam - sigma\| | 6.39e-08 (bar 0.5) |
| compare (iteration at the pre-Newton state, same factors) | lam 7.1418757139560144615 in 2 steps; lam(after) - lam(before) +9.318e-16 (gamma -1.827e-17) |
| against job 1 (M 384) | lam +6.389e-08, gamma -1.253e-09 |
| whole run | wall 15:32:30 (55950 s); peak RSS 2.83 GB; 6.0 cores busy on average (CPU 3 d 21 h 3 min); exit 0 |

Bars: control `--mutate=chart` fired, \|F\| 1.818e-07 against the 1e-10 bar (`v2/d3028_m320/control.log`); chart check below 1e-13;
Newton step below 1e-20; residual below 1e-15; last \|dlam\| 3.2e-23 against 1e-13 \|lam\|; guard passed. Saved state `d3028_m320_newton.npz`.
The M 384 and M 320 values differ by 6.4e-08 in lam; no other M was run, so this difference is not split into discretization and
iteration error. The 1e-7 bar of the forecast is met.

Forecast scored: factor 40646 s against 22000 (15000-38000): MISSED, 1.85x the forecast and 1.07x the top of the range; the factor ran beside
my timing, test and low-memory build runs of task #1153 (three builds of 71 min and two test compiles at nice 10, 4 jobs), whose cost is
not measured. Peak RSS 2.83 GB against 2.8 (2-4): in range. Steps 3 against 4 (3-7): in range, at the bottom. lam within 1e-7 of job 1's:
yes, 6.4e-08.
