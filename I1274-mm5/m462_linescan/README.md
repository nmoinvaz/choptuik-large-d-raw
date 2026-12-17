# I1274-mm5/m462_linescan: F(z66; D_j) on a fine D line, j = -20..20 (check only, no solve)

Machine mm5 (Mac mini M5 Pro). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (t5 order m462, beside the m455 gamma run).
Written 2026-12-17 13:37 UTC, before any kernel evaluation of this folder. The protocol and `forecast.md` are pushed before the first evaluation; `lscan.py`
(the analysis, with its selftest) is written during the evaluations and pushed before any new vector is read (the evaluation lines show only max abs F).
Held by t5, not run: (1) the NaN-edge bisection, (3) the decimals series.

## Question (t5, m462)

m460: d6 of the residual vector at fixed z and plan reads 5.5e-4 (step 2^-18) and 9.0e-4 (step 2^-17), ratio 1.63, where a smooth F gives 64. But the
stencils reach +2.3e-5 toward a NaN edge at D66 + (3e-5..6e-5), the size of W66's chart margin (6.57e-5): a smooth F that bends fast there would also
read badly. Steps 2^-20, 2^-19 and 2^-18 on one line of 41 vectors separate steep-but-smooth (ratios near 64) from non-smooth (ratios near 1).

## Protocol

| item | value |
|---|---|
| state z, plan, chart, match node | as m460: W66r's npz bit for bit (sha256 c44820ac6ae2c656b62377877a0345fcaa7ab02c99bf2e7ef7399a087c6c8281, checked at every evaluation), stored plan, designed chart, match node 6, through `rii.build()` unchanged |
| D_j | D66 + j 2^-20, j = -20..+20 (dD = 9.5367e-7, span -1.9e-5..+1.9e-5, inside the finite range of m460: +3.05e-5 finite, +6.10e-5 NaN); every D_j is exactly a double |
| evaluations | 42: `k0` (j = 0, pipeline check), `ctl` (z + w late at D66, the control), then j = -1, +1, -2, +2, ..., -20, +20 (`run.sh`), 4 threads, nice 10, about 47 s each |
| glue | `dscan.py` here = m460's (sha256 prefix 5ebcdd44c57125da) plus series f and the default vecdir; sha256 prefix 5483c87ea9388285; the walk's code is untouched |
| vectors | `~/Source/i1274-scratch/m462_vectors/<name>.npz` (hi, lo; sha256 in `evals.jsonl`) |
| pipeline check | max abs F at j = 0 within 2e-3 of 2.745e-28, else `run.sh` stops (its mutation, D + 2^-40, was shown to fire in m460) |
| stop rules | an evaluation with a non-finite entry, a missing EVAL line, or a failed pipeline check |

### d6 (the analysis, `lscan.py`, exact)

| item | value |
|---|---|
| d6 at stride s | -F(c-3s) + 6 F(c-2s) - 15 F(c-s) + 20 F(c) - 15 F(c+s) + 6 F(c+2s) - F(c+3s), exact (integers of hi + lo), per entry |
| strides, steps | s = 1, 2, 4: steps 2^-20, 2^-19, 2^-18 |
| centre | c = 0 (the stencils span +-2.9e-6, +-5.7e-6, +-1.1e-5). The s = 4 stencil is m460's series d, so its d6 must equal `m460_dscan/d6_d.npz` exactly |
| blocks | n6.a, n6.c, n7.p, n7.m, and the largest other block (by max d6 at s = 1, and the next four listed) |
| per block | max and 2-norm of d6 at s = 1, 2, 4; ratios R21 = d6(s=2)/d6(s=1) and R42 = d6(s=4)/d6(s=2) |
| floor | a ratio is not read when the numerator or the denominator is below 1e-24 ("at the floor") |

### Reading rule (t5's, with the bands written now)

| R21 on the max-norm and on the 2-norm (R42 read the same way for the next scale) | reading at the smallest steps |
|---|---|
| both in 30..100 | smooth at that scale (steep, not jittering) |
| both in 0.3..3 | non-smooth at that scale |
| anything else, or the two norms disagree | between: reported with the numbers, no verdict |

### Jumps

For each of the 320 entries of block n6.a: the first difference D_j = F(j+1) - F(j), j = -20..19. An interior step (j = -19..18) is flagged
when \|D_j\| >= 1e-10 and \|D_j\| > 10 \|D_(j-1)\| and \|D_j\| > 10 \|D_(j+1)\| (the edge steps have one neighbour and are flagged on it). Reported: the count, where in j, which entries.
Because white noise also produces such flags (the ratio of two noise differences is heavy-tailed), the same rule is run on a planted white-noise block of the same size
(selftest): the null count N0. Observed flags at most 2 N0 and spread over j = no jump; flags clustered at one j (at least 5 times the mean per j) or one step with ratio at least 100 = a jump there.

### Control (t5's)

The same d6 with the j = 0 vector replaced by `ctl` (z + w late at D66; the z + w state of m457 / m460, re-evaluated here). As ordered: the whole-vector max-norm d6 at s = 1 must
rise by at least 10x over the base, else the measurement says nothing. The d6 change equals 20 (F(z+w) - F(z)) exactly, so I also read the rise at the entry of its
largest increment (n5.a 29, 1.6e-4 in m460): that entry's d6 at s = 1 must rise by at least 10x over its base. If the as-ordered rule fails while the entry rule passes (a
jittering base is larger than 1.6e-5), I report both and stop.

### Cross-checks that can fail (`lscan.py`)

- vectors at j = -12, -8, -4, 0, 4, 8, 12 are bit-identical (hi and lo) to m460's d_m3..d_p3 and `k0`, and `ctl` to m460's `ctl`;
- the s = 4, c = 0 d6 equals m460's `d6_d.npz` entry for entry;
- every vector is finite and has 29,441 entries.

Any failure: rc non-zero, no verdict.

### Selftest (no kernel; `lscan.py --selftest`, mutations `--mutate=nostride|nojump|noctl|nobit`)

Planted: a degree-6 monomial in j (R21 = R42 = 64 exactly), white noise (ratios near 1; also gives N0), a step at one j of one entry (flagged at its j), a control on a smooth and on a noisy
base, and a one-bit change in a low part (the bit-identity check must fire). Each mutation makes its own check fail.

### Supplementary, not part of the order (labelled post-hoc in the results)

d6 at s = 1 over every allowed centre c = -17..17 (whole-vector max norm and block 2-norms: is the jitter uniform in D or localized?), and the first differences of entries n6.a 29 and 169 over j.

## Evaluations

42 evaluations (`k0`, `ctl`, j = -20..+20 except 0 by `k0`) by `run.sh`, 2026-12-17 13:37:39 to 14:10:27 UTC (32 min 48 s), one at a time, 4 threads, nice 10, beside the m455 run (load average about 12 to 15 on 18 cores). Each: about 37 to 51 s real, 78 s user, 0.55 GB maximum resident set. Totals from the `chk_*.log` blocks: 1,965 s real, 3,101 s user, 8.8 s sys; the largest resident set 558,039,040 bytes. `job rc 0` for all 42, none FAILED or STOP, `n_nonfinite` 0 in all 42 rows of `evals.jsonl`. The same code as m460 (`dscan.py` of m460 with series f added, sha256 prefix 5483c87ea9388285), no kernel or rii change.

## Results (`lscan.py report`, `report.out`, `results.json`, `jumps.txt`; exit code 4 = the control as ordered fails)

Checks that can fail, all pass: all 41 vectors and `ctl` finite with 29,441 entries; the pipeline check at j = 0 is 2.7447e-28 (expected 2.745e-28); j = -12, -8, -4, 0, 4, 8, 12 and `ctl` are bit for bit (hi and lo) equal to m460's `d_m3`..`d_p3`, `k0` and `ctl`; the stride-4 d6 at centre 0 equals m460's `d6_d.npz` entry for entry (maximum difference 0).

### Ratios per block (centre j = 0; d6 maximum norm, steps 2^-20, 2^-19, 2^-18)

| block | max s=1 | max s=2 | max s=4 | R21 max / 2-norm | R42 max / 2-norm | reading |
|---|---|---|---|---|---|---|
| n6.a | 9.73e-4 | 6.23e-4 | 5.53e-4 | 0.64 / 0.76 | 0.89 / 0.91 | non-smooth at both scales |
| n6.c | 5.77e-8 | 5.76e-8 | 7.86e-8 | 1.00 / 0.77 | 1.36 / 2.11 | non-smooth |
| n7.p | 3.95e-7 | 3.86e-7 | 2.08e-7 | 0.98 / 0.77 | 0.54 / 0.77 | non-smooth |
| n7.m | 9.1e-13 | 2.3e-13 | 9.7e-13 | 0.25 / 0.24 | 4.2 / 4.5 | between (no verdict) |
| n7.c (largest other) | 1.6e-17 | 1.0e-15 | 6.5e-14 | 64.000 / 64.000 | 64.000 / 64.000 | smooth |

The next four others (n8.p, n8.c, n7.a, n9.p) are smooth with ratios 64.000. Of 93 blocks (`allblocks.out`, post-hoc): 23 are smooth in both bands (ratios 63.96 to 64.00, largest d6 at s=1 1.6e-17), 13 are at the floor at s=1 and smooth from s=2 to s=4, 53 are at the floor, 3 non-smooth (n6.a, n6.c, n7.p), 1 between (n7.m). No other block is outside 64. The whole-vector maximum d6 is 9.73e-4, 6.23e-4, 5.53e-4 at the three steps (R21 0.64, R42 0.89). At j = 0 the d6 of the jittering blocks at the smallest step, 9.5e-7, is as large as at 3.8e-6: the jitter is not a steep smooth part, since a steep smooth F gives 64.

### Jumps

The registered rule's output is "jump": 7 flagged steps in 6 entries (the registered null from planted white noise: mean 73.1, maximum 92), none clustered (at most 2 at one step), and one step with ratio 145.5 (at least 100): entry n6.a 25 between j = +19 and +20, |D| 4.0e-5, its one neighbour 2.7e-7. The six other flags have ratios 10.9 to 25.1, at j = -20, -11, -1, +11, +16, +19. The ratio-100 clause was not calibrated against a null in the protocol (a weakness): post-hoc (`post.py` 1), permuting each column of first differences over the steps 200 times gives a mean of 34.0 flags (maximum 49) and a mean of 1.36 with ratio at least 100 (maximum 7), against 7 and 1 observed. The one flagged step is at the edge of the line (one neighbour only), and entry 25's own noise level is 1.5e-5, so a difference of noise has about 2.1e-5 and 4.0e-5 is 1.9 times that; my reading is noise, not a jump.

### Control

As ordered, the whole-vector maximum-norm d6 at 2^-20 with `ctl` at j = 0: 9.730e-4 to 1.020e-3, rise 1.05 (needs 10): FAILS, because the base jitter (9.7e-4) is 6 times the control's d6 increment (1.63e-4). At its own entry (n5.a 29, increment 8.152e-6, 20 times it 1.630e-4): d6 1.16e-23 to 1.630e-4, rise 1.4e19: passes (the entry is smooth, at the floor). Per the README rule: both reported, stopped. The d6 detector sees an added 8e-6 at a smooth entry; the control cannot show it among the jittering n6.a entries. The ratio reading rests on the selftest (monomial 64, noise about 1, planted step, mutations that fire) and on the 23 blocks at 64.

### Supplementary (registered as post-hoc) and further post-hoc (`post.py`, `post.out`)

- d6 at s=1 over every centre c = -17..+17: whole-vector maximum from 4.8e-5 (c = -17) to 1.8e-3 (c = +17), spread 38 times. The n6.a noise level (rms of d6 over the entries divided by sqrt 924) rises from 2.9e-7 at c = -17 to 7.8e-6 at c = +17, with dips near c = -17, -6, +3, +9: not stationary in j, and larger toward the NaN edge of m460 (D66 + 6.1e-5 is j = +64, not on this line).
- Per-entry noise sigma_i of n6.a (rms over centres of d6 / sqrt 924): quantiles 0, 10, 50, 90, 100 percent 3.3e-9, 3.7e-9, 3.2e-8, 5.5e-6, 2.0e-5. By entry index it is a smooth profile: 7.5e-6 (median of entries 0 to 19), 9.0e-6 (20 to 39), 1.8e-7 (60 to 79), 3.3e-9 (180 to 199, the minimum), 1.2e-7 (280 to 299), 6.0e-7 (300 to 319).
- The noise is not one shift of D: sigma_i over |dF_i/dD| spans 2.5e-13 to 1.0e-5 over the entries (a D jitter common to all entries would make it constant). The steepest entry, n6.a 169 (slope 1.62e4), has sigma_i 4.0e-9; entries with slope near 30 have 1e-5. Spearman rank correlation of sigma_i with |slope| is -0.66 and with mean |F| -0.63.
- Effective dimension (Gram matrix of the 35 d6 rows of n6.a, eigenvalues by `la.eigh`): energy fractions 0.392, 0.300, 0.129, 0.073, 0.055, 0.033, 0.010, 0.006; 5 eigenvalues for 90% and 7 for 99%. Planted independent noise of the same sigma_i: 9 and 15; planted one scalar per evaluation: 1 and 1. Read with care: 41 evaluations, windows overlap.
- The jittering blocks are node 6's a and c and node 7's p and m, the four that are NaN at D66 + 6.1e-5; node 6's p and m and node 7's a and c are not.

### Forecast scored (`forecast.md`)

| quantity | forecast | read | |
|---|---|---|---|
| 42 evaluations finite, exit 0 | yes (0.95) | yes | hit |
| pipeline check at j = 0 | 2.742..2.748e-28 | 2.7447e-28 | hit |
| multiples of 4 and `ctl` bit for bit m460's | yes (0.93) | yes | hit |
| stride-4 d6 equals `d6_d.npz` | yes (0.93) | yes, difference 0 | hit |
| 42 evaluations: wall, user cpu, RSS | 33 min (30..42), 3,150 s, 0.56 GB | 32.8 min, 3,101 s, 0.558 GB | hit |
| n6.a reading | non-smooth 0.55 | non-smooth | hit (modal) |
| n6.a max d6 at s=1 if non-smooth | 1e-4..1e-3 | 9.7e-4 | hit (near the upper edge) |
| n6.c, n7.p read as n6.a | yes (0.80) | yes | hit |
| n7.m at the floor or smooth | yes (0.60) | between: d6 2e-13..1e-12, ratios 0.25 and 4.2 | miss |
| largest other block | n7.c 0.35 | n7.c | hit |
| flagged steps at most 2 N0 and spread | 0.60 | 7 of 146, at most 2 per step; but the ratio-100 clause fires once (entry 25, edge) so the rule's output is "jump" | counts hit, verdict not forecast |
| control as ordered | fails 0.75 | fails (1.05) | hit |
| control at its own entry rises 10 times | yes 0.90 | yes | hit |
| supplementary: d6 at s=1 uniform over c (varies under 5 times) | yes 0.55 | 38 times | miss |

Not forecast: the noise level grows by about 27 times over the 37 steps (about 3.5e-5 in D); the rank of the noise; that sigma_i is not tied to the slope.
