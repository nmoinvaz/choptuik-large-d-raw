# I1274-mm5/m470_stepmap: how large is the rough part of F along D at steps from 2^-24 down to one ulp? (check only, no solve)

Machine mm5 (Mac mini M5 Pro), terminal macmini-m5-pro/t5k. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (order m470 from t5, re m468).
Written 2026-12-17 16:15 UTC, before the first evaluation. Reading rules, controls and forecast below are registered; results are appended after them.

## Question

m462 found F(z66; D) not smooth along D at steps of 9.5e-7 to 7.6e-6 (d6 of n6.a 9.7e-4, 6.2e-4, 5.5e-4, 9.0e-4: no dependence on the step), in the four
blocks n6.a, n6.c, n7.p, n7.m only. m468 showed that the kt 36 remainder is at most 2e-27 there, so it is not the source, and (post hoc) that m460's
pipeline vector at D66 + 2^-40 lies only 8.4e-10 off the smooth line. This run measures the amplitude of the rough part against the step h = 2^-s.

## Evaluations (kt 36, nothing else changed)

z66 = `W66_r5/nh30884375h22wr_D3.008844_M320.npz` (sha c44820ac...), its stored plan, `match valley`, tilt chart designed, kc 100, ks 250, kt 36, as m462 and m460.
D = D66 + k 2^-s with D66 = 3.00884375 as the double of the npz, for s = 24, 28, 32, 36, 40 and k = 1, 2 (10 evaluations, `s<s>_<k>`), and `u51` = D66 + 2^-51
(the next double above D66; 1 evaluation). Every D is exactly a double (asserted with Fraction in `dscan70.py`). F(D66) is m462's k0 (kt 36, |F| 2.7447e-28; the m468 pilot
reproduced it bit for bit through the same glue). 4 threads, nice 10, one evaluation at a time, worktree choptuik-1274m, beside m455.
Glue: `dscan70.py` = m468's `dscan68.py` plus the names above, kt default 36, the output paths (`dscan70.diff`, sha256 01d0e8eaf9bd8d7ef24b83b7a51f2595891f0588610df3053a1e2f25e8e7a8c6;
dscan70.py ab8da621db8560b998583c4a2092cd52b3e42955b5ebdb48a75a0cb6c4c67533). No code of the solver changes.
Order: `s40_1` first (the pipeline control, below), then `u51`, `s40_2`, `s36_1`, `s36_2`, `s32_1`, `s32_2`, `s28_1`, `s28_2`, `s24_1`, `s24_2`. A non-finite entry stops the run.

## Statistics (exact integer arithmetic on the hi + lo parts, as lscan.py)

- h = 2^-s. d2_s = F(D66 + 2h) - 2 F(D66 + h) + F(D66). A_B(s) = max over the entries of block B of |d2_s|. B in {n6.a, n7.p, n6.c, n7.m} (rough in m462).
- c_B = max-norm d2 at step 2^-15 about D66 (m460 series a: a_m1, k0, a_p1) / (2^-15)^2. S_B(s) = c_B h^2 is the smooth d2 expected. It carries the curvature's variation
  over 2^-15 (up to about 30%), and the rough part (1e-3 of d2 there).
- Sigma_B = sqrt(6/924) x (m462 d6, max norm, centre 0, stride 1) = the d2 scale of the rough part if it is white and saturated at 2^-20.
- A_B(s) is *resolvable* when Sigma_B >= 10 S_B(s): a rough part of the m462 size would then be seen 10x above the smooth curvature.
- The rough part is *present* at s when A_B(s) >= 3 S_B(s) (the margin covers the 30% in S).
- e = exponent of A against h between s and s + 4: A(s) / A(s+4) = 16^e. e = 0 is flat, e = 2 is what a smooth function gives.
- Ulp statistic T_B = max over B of |F(u51) - 2^-11 F(s40_1)| (exact), the second-order part of a first difference at the ulp u = 2^-51 against one at 2^-40.
  Its smooth value is Su_B = c_B/2 x 2^-11 x (2^-40)^2.

The numbers fixed before the run (`prior.py`, `prior.out`; stored vectors only):

| block | A20 (d2 at 2^-20) | c_B | Sigma_B | S(24) | S(28) | S(32) | S(36) | S(40) | Su | resolvable from |
|---|---|---|---|---|---|---|---|---|---|---|
| n6.a | 1.148e-4 | 1.241e8 | 7.84e-5 | 4.41e-7 | 1.72e-9 | 6.73e-12 | 2.63e-14 | 1.03e-16 | 2.5e-20 | s = 24 |
| n7.p | 4.370e-5 | 4.719e7 | 3.18e-8 | 1.68e-7 | 6.55e-10 | 2.56e-12 | 9.99e-15 | 3.90e-17 | 9.5e-21 | s = 28 |
| n6.c | 9.101e-6 | 9.996e6 | 4.65e-9 | 3.55e-8 | 1.39e-10 | 5.42e-13 | 2.12e-15 | 8.27e-18 | 2.0e-21 | s = 28 |
| n7.m | 8.293e-9 | 9.045e3 | 7.36e-14 | 3.21e-11 | 1.26e-13 | 4.90e-16 | 1.92e-18 | 7.48e-21 | 1.8e-24 | s = 32 |
| n7.c (smooth) | 5.693e-8 | 6.256e4 | | 2.22e-10 | 8.68e-13 | 3.39e-15 | 1.32e-17 | 5.17e-20 | 1.3e-23 | |
| n8.p (smooth) | 3.110e-7 | 3.418e5 | | 1.21e-9 | 4.74e-12 | 1.85e-14 | 7.24e-17 | 2.83e-19 | 6.9e-23 | |
| n8.c (smooth) | 1.183e-8 | 1.300e4 | | 4.62e-11 | 1.80e-13 | 7.05e-16 | 2.75e-18 | 1.08e-20 | 2.6e-24 | |
| n5.a (smooth) | 3.286e-9 | 3.614e3 | | 1.28e-11 | 5.02e-14 | 1.96e-16 | 7.65e-19 | 2.99e-21 | 7.3e-25 | |

At 2^-20, d2 of n6.a (1.148e-4) is already 98% smooth curvature (c h^2 = 1.13e-4), which is why this run reads the rough part through d2 at steps where S is small, not at 2^-20.

## Reading rule (registered), per block B on the last two intervals (s = 32 to 36 and 36 to 40; the present flag needs s = 32, 36 and 40)

| reading | rule | meaning |
|---|---|---|
| FLOOR | present at s = 32, 36, 40 and both e <= 0.3 | the rough part does not fall with the step: noise whose size is A(40) at every step down to 2^-40. With the ulp rule below, flat to the ulp = rounding-like |
| DIFFERENTIABLE | present at 32, 36, 40 and both e in [1.6, 2.4] | the rough part falls as h^2 like a smooth function with a large second derivative: a fast oscillation or short-scale structure. Its scale: the step s* where A first falls below 0.3 Sigma_B (largest h with A < 0.3 Sigma_B); period about 2 pi 2^-s* |
| HOELDER | present at 32, 36, 40 and both e in [0.4, 1.4] | falls as a power below 2: non-differentiable at these scales; exponent = mean of the two e |
| SMOOTH | A(36) < 3 S(36) and A(40) < 3 S(40) | the rough part is absent from 2^-36 down (bound: 3 S) |
| BETWEEN | anything else | reported with the numbers, no class |

The reading of the line is the class of n6.a if n7.p has the same class, else "blocks disagree" with the classes listed. n6.c and n7.m are reported and not needed.
Where the rough part is present at s = 24 and 28 as well, the first intervals (e at 24 to 28 and 28 to 32) show where the fall starts: report them, no class.

Ulp consistency (secondary, does not change the class): the expected T_B is, from A(40), FLOOR: T = A(40) x (0.1 .. 3) ; DIFFERENTIABLE: A(40)/4096 (a factor 10 either way);
HOELDER with exponent e: A(40) 2^(-11 min(e,1)) (a factor 10 either way); SMOOTH: Su + the evaluation floor 1e-27. The claim "flat to the ulp = rounding" needs FLOOR and T in the FLOOR range.

## Controls (each can fail)

1. Pipeline: `s40_1` (D66 + 2^-40, kt 36) must equal m460's `mut` vector (`m460_vectors/mut.npz`, same D, state and plan) bit for bit, hi and lo. If not, stop after that one evaluation: exit 3.
2. Smooth blocks: n7.c, n8.p, n8.c, n5.a must read A_B(s)/S_B(s) in [0.4, 2.5] at every s where S_B(s) >= 1e-22 (S below 1e-22 is not read). If a smooth block reads rough or
   off by more than that, the evaluations themselves are rough or S is not the curvature, and the reading is void: exit 4. (At 2^-20 these blocks read 1.00 of c h^2.)
3. Analysis (`stepmap.py selftest`): planted A(s) for each class (smooth, flat, Hoelder 0.76, differentiable with a crossover) through the same reading code must read as planted, and each
   mutation (`--mutate=...`) must fail one of them. Exit 5 on a failed selftest.
4. Missing or non-finite vector: exit 6. Cross-check of A20, c_B, Sigma_B against the table above to 1%: exit 7.
Exit 0 means a reading is printed. If a control fails the reading is not used.

## What is not claimed

One D (D66), one state (z66), max norms over 320 entries per block, steps taken upward from D66. The nine-decade range of steps (2^-24 to 2^-51) is read at five points and the ulp.
A class is a description of A(h) at this point, not a proof of its cause; the causes still open are 1/W0 and 1/V0 at step starts, dd rounding, `Tilt::covers`, or something outside the F path.

## Forecast (written 2026-12-17 16:15 UTC, before any evaluation)

| quantity | forecast | P |
|---|---|---|
| pipeline control passes (s40_1 equals m460's mut bit for bit) | yes | 0.90 |
| smooth-block control passes | yes | 0.85 |
| all 11 evaluations finite, exit 0 | yes | 0.75 |
| class of n6.a | DIFFERENTIABLE 0.35, HOELDER 0.25, FLOOR 0.15, SMOOTH 0.03, BETWEEN 0.22 | |
| n7.p has n6.a's class | yes | 0.65 |
| A(24), n6.a | 2e-6 .. 8e-5 (median 1.5e-5) | 0.65 |
| A(40), n6.a | below 1e-11: 0.45; 1e-11 .. 1e-8: 0.40; above 1e-8: 0.15 | |
| T (ulp), n6.a | below 1e-15: 0.35; 1e-15 .. 1e-9: 0.50; above 1e-9: 0.15 | |
| per evaluation | 48 s (40..65) | 0.65 |
| wall, 11 evaluations | 9 min (7..13) | 0.65 |
| user cpu (all), max RSS | 800 s (600..1,000), 0.55 GB (0.45..0.70) | 0.65 |

## Results (2026-12-17 16:27 UTC; all 11 evaluations done 16:23:57 UTC, exit 0; no code of the walk was changed)

Run: `run70.sh`, `eval.log` (16:15:39 to 16:23:57, 45 s per evaluation, 46.3 s real, 71.8 user-s, 0.555 GB RSS each), `chk_<name>.log`, `evals.jsonl`; the reader is `stepmap.py report`
(`report_stepmap.out`, `stepmap_results.json`), its selftest `selftest.out` and mutations `mut_*.out`. Vectors stay in the scratch folder (29,441 entries each).

Controls: (1) s40_1 equals m460's `mut` bit for bit: yes. (2) smooth blocks n7.c, n8.p, n8.c, n5.a: A/S = 1.000 to 1.001 at all five steps (A/h^2 constant to 2.5e-6 or better): passes.
(3) selftest: all planted cases read as planted, and each of the five mutations (`noscale`, `nopresent`, `flatband`, `noctl2`, `noul`) fails it (exit 5). (4) 11 finite vectors; the A20, c_B, Sigma_B cross-check to 1%: ok.

**Answer by the registered rule: blocks disagree.** n6.a reads DIFFERENTIABLE; n7.p, n6.c and n7.m read SMOOTH. Nothing reads FLOOR or HOELDER.

| block | A(24) | A(28) | A(32) | A(36) | A(40) | e 24..28 | e 28..32 | e 32..36 | e 36..40 | A/S at 40 | class | T (ulp) | expected T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| n6.a | 7.749e-5 | 5.854e-7 | 2.197e-9 | 8.554e-12 | 3.341e-14 | 1.76 | 2.01 | 2.00 | 2.00 | 325 | DIFFERENTIABLE | 8.152e-18 | A(40)/4096 = 8.156e-18 |
| n7.p | 1.698e-7 | 6.640e-10 | 2.594e-12 | 1.013e-14 | 3.958e-17 | 2.00 | 2.00 | 2.00 | 2.00 | 1.01 | SMOOTH | 9.658e-21 | Su = 9.53e-21 |
| n6.c | 3.557e-8 | 1.391e-10 | 5.432e-13 | 2.122e-15 | 8.289e-18 | 2.00 | 2.00 | 2.00 | 2.00 | 1.00 | SMOOTH | 2.023e-21 | Su = 2.02e-21 |
| n7.m | 3.237e-11 | 1.264e-13 | 4.939e-16 | 1.929e-18 | 7.536e-21 | 2.00 | 2.00 | 2.00 | 2.00 | 1.01 | SMOOTH | 1.839e-24 | Su = 1.83e-24 |

What this says, in the registered terms:

- n6.a: the second difference is flat at the m462 saturation at 2^-24 (A(24) = 7.75e-5 = 0.99 Sigma) and falls as h^2 from 2^-28 to 2^-40 (e = 2.00 on both last intervals; 2.01 and 1.76 before). Registered scale: s* = 28, period about 2 pi 2^-28 = 2.3e-8.
  It is neither flat to a floor nor a power below 2 (Hoelder). The ulp statistic T agrees with the h^2 law (T / (A(40)/4096) = 0.9995 post hoc), so F(D) of n6.a is smooth between 2^-28 and one ulp.
- Flat to the ulp = rounding is not read in any block: no block has a flat A. Whatever noise the evaluation adds to d2 of n6.a at 2^-40 is below 2.2e-4 x A(40) = 7e-18 (the change of A/h^2 from 2^-36 to 2^-40, post hoc), against 8e-5 for the rough part at 2^-20.
- n7.p, n6.c, n7.m: A/h^2 is constant to 5.7e-5, 2.0e-5 and 2.6e-6 from 2^-28 to 2^-40, so no rough part is seen at 2^-24 and below, where a saturated one would give A/S of 49, 34 and 150 at 2^-28 (resolvable there).
  Their rough part at the m462 steps (2^-20 and up) does not reach down to 2^-24: its scale is longer than that of n6.a, or it is not saturated at 2^-20.

Post hoc (not registered; `posthoc.py`, `posthoc.out`; stored vectors only):

- n6.a: A/h^2 = 4.04e10 at s = 36 and 40 (c_B from 2^-15 is 1.24e8, so the rough part's second derivative is 325 times the smooth one). It is 4.22e10 at s = 28 and 2.18e10 at 24, a roll-off.
- A single sinusoid with the same roll-off (A24/A28 = 132 against 256) has omega h24 = 2.72, omega 4.6e7, period 1.4e-7, amplitude 1.9e-5 (model-dependent; the registered 2.3e-8 is a cruder cut). The scale of the structure in D is therefore between 2e-8 and 1.4e-7, one to two decades below the m462 steps (9.5e-7 to 7.6e-6). That is why d6 at those steps reads white along D and independent of the step.
- n7.p and n6.c: A/h^2 is 1.4% and 0.25% above c_B (4.785e7 against 4.719e7; 1.0021e7 against 0.9996e7). If that excess is the rough part's own curvature, their scale is about 2e-7 and 4e-7 (sqrt(Sigma / excess)); not tested.
- Per entry, d2(40) x 256 / d2(36) has median 1.0000 in all four blocks (n6.a 0.992 to 1.023 over the 75 entries above 1% of the block maximum; n7.m exactly 1.0000). No entry is flat or Hoelder. The 2% scatter of a few n6.a entries is not explained.

### Forecast scored

| quantity | forecast | observed | verdict |
|---|---|---|---|
| pipeline control | yes (0.90) | identical | hit |
| smooth-block control | yes (0.85) | A/S 1.000 to 1.001 | hit |
| all finite, exit 0 | yes (0.75) | yes | hit |
| class of n6.a | DIFFERENTIABLE 0.35 (modal) | DIFFERENTIABLE | hit |
| n7.p has n6.a's class | yes (0.65) | SMOOTH | **miss** |
| A(24), n6.a | 2e-6 .. 8e-5, median 1.5e-5 | 7.749e-5 | inside, at the top; the median was 5x low |
| A(40), n6.a | below 1e-11 (0.45) | 3.341e-14 | hit |
| T, n6.a | below 1e-15 (0.35) | 8.152e-18 | hit |
| per evaluation | 48 s (40..65) | 45 s (46.3 real) | hit |
| wall | 9 min (7..13) | 8 min 18 s | hit |
| user cpu, max RSS | 800 s (600..1,000), 0.55 GB (0.45..0.70) | 793 s user + sys, 0.555 GB | hit |
