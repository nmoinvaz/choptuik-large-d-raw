# I1274-mm5/m468_t1t2: T1 (is the rough part of F along D an oscillation?) and T2 (does kt 48 remove it?)

Machine: mm5 (Mac mini M5 Pro). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (order m468 of t5, after m467).
Rules and forecast written 2026-12-17 15:18 UTC, before any T1 or T2 computation. Disclosed here, not later.

## Question

m467 ranked the truncation remainder of the fixed-order series (candidate 1) above dd rounding (candidate 3) as the source of
the roughness of F(z66; D66 + j 2^-20) in n6.a, n6.c, n7.p, n7.m. T1 reads the stored vectors (no solver). T2 evaluates the m462
line with kt 48 instead of 36 (check only, 4 threads, nice 10, beside m455). T3, T4 and the NaN bisection stay held.

## Inputs

| item | where |
|---|---|
| z66 line, j = -20..20 | `~/Source/i1274-scratch/m462_vectors/{k0,f_m<j>,f_p<j>}.npz` (m462, raw c727007d0) |
| z65r line, same D_j | `~/Source/i1274-scratch/m463_vectors/{g_z,g_m<j>,g_p<j>}.npz` (m463, raw bb5e00c41) |
| analysis code reused | `m462_linescan/lscan.py` (`to_int`, `to_float`, `d6_int`), `dscan.py` (labels, C6) |

d6 is the exact sixth difference along j at stride 1 (stencil 1, -6, 15, -20, 15, -6, 1 up to sign), centres c = -17..17,
35 values per entry.

## T1: reading rule (registered)

Per state (z66, z65r) and per block (n6.a, n6.c, n7.p, n7.m), the 320 entries of the block each give a sequence s_e[c].
Each is divided by the block's amplitude at that centre, E[c] = sqrt(sum_e s_e[c]^2), which removes the growth of the
amplitude with j (m462: 27x from j = -17 to +17). The pooled autocorrelation is

    rho(k) = [sum_e sum_c s_e[c] s_e[c+k] / (35 - k)] / [sum_e sum_c s_e[c]^2 / 35],   k = 1..12, no mean removed.

White input through the stencil gives sigma(k) = -0.857, 0.536, -0.238, 0.071, -0.013, 0.001 for k = 1..6 and 0 after.
A single frequency of period P (in j) gives rho(k) = cos(2 pi k / P) at every k. The sign pattern is the fraction of
(e, c) with s_e[c] s_e[c+1] > 0: white 0.17, smooth near 1, period 2 near 0.

| class | rule |
|---|---|
| smooth (S) | rho(1) >= 0.5 |
| white (W) | max over k = 1..6 of \|rho(k) - sigma(k)\| <= 0.25 and max over k = 7..12 of \|rho(k)\| <= 0.25 |
| oscillation (O) | not S, not W, and the best single-frequency fit cos(2 pi k / P), P on a grid 2..60 step 0.05, has rms error over k = 1..12 below 0.5 times the white pattern's rms error and below 0.2; P is reported |
| unclear | none of the above |

Candidate 1 is read as supported by an oscillation with a period (class O or S) and candidate 3 by W. The supplementary
(unnormalized) rho is printed too. Sampling note: 35 centres per entry; rho(k) has a standard error near 0.07 pooled over
entries when the entries are independent and larger when they share a phase, so the 0.25 band is not tight.

Pass bars of the code (every check can fail): planted white noise reads W with the sigma pattern within 0.1; a planted
sinusoid of period 3.7 with noise reads O and P within 0.2; a planted smooth growing function reads S; a mutation (the
stencil replaced by a first difference; the envelope normalization dropped on a growing planted input) must change the
reading, as listed in `selftest.out`.

## T1: what candidate 1 predicts about the period (arithmetic, registered before reading the data)

m = min(c - x + omega x_theta) is the design margin, 6.5725e-5 for W66r (state meta). Near its minimum the quantity is
m + (kappa/2)(x - x*)^2, the series' pole pair is at x* +- i rho with rho = sqrt(2 m / kappa), and the step's remainder
after kt + 1 = 37 orders is about (h/|t*|)^37 e^(-i 37 arg t*), t* = x* - x0 + i rho. With a = x* - x0:

    d arg t*/dD = a/(a^2 + rho^2) * d rho/dD,   d rho/dD = m' rho/(2 m)   (m' = dm/dD)
    |d arg t*/dD| <= |m'| / (4 m)        (largest at a = rho; kappa drops out)

If the NaN edge at D66 + 6.1e-5 is the margin reaching 0 and m is linear in D, m' = -m/6.1e-5 and |d arg t*/dD| <= 4.1e3 per
unit D. Per j (2^-20 = 9.54e-7): the phase of the remainder turns at most 37 x 4.1e3 x 9.54e-7 = 0.145 rad, so a period
of at least 43 j: slower than the 35-centre window. The amplitude turns as fast: |d ln A / dj| <= 0.145 (observed d6 growth: ln 27 / 34 = 0.097).
A remainder of amplitude A whose phase turns at omega rad/j has d6 = A (2 sin(omega/2))^6. The observed d6 is 9.7e-4 (n6.a)
and |F| over the line is at most 0.3 (|F| at j = +-1 is 1.6e-2, linear in j), so A <= 0.3 and (2 sin(omega/2))^6 >= 3.2e-3, which
needs omega >= 0.39 rad/j: a period of at most 16 j. So under candidate 1 as modelled either the period is at most 16 j,
which needs |m'| >= 2.7 x the NaN-edge value, or the amplitude is above 1e2, which F's size excludes. T1 measures the period.

## T2: protocol and reading rule (registered)

| item | value |
|---|---|
| evaluation | the m462 line: z66 (`W66_r5/nh30884375h22wr_D3.008844_M320.npz`, sha c44820ac...), its stored plan, D_j = D66 + j 2^-20, j = -20..20, plus the control (z + w late at D66) |
| change | `meta["kt"] = 48` in the patched `load` of my glue (`lowD_gamma.solver_kw` reads `meta.get("kt", 36)`); kc 100, ks 250, plan, chart, match and D are unchanged |
| order | j = 0 first (pipeline: record |F|, not a stop), ctl, then j = -1, +1, ..., -20, +20 |
| resources | one evaluation at a time, 4 threads, nice 10 (jobm3.sh), worktree choptuik-1274m, beside m455 |
| analysis | per block d6 at strides 1, 2, 4, centre 0, as m462's `lscan.py` (max norm and 2-norm), q_s = d6(kt 48) / d6(kt 36) with the kt 36 values from m462's report.out; R21 = d6(s=2)/d6(s=1) |

Primary reading, on n6.a, n6.c, n7.p (n7.m is at the level of 1e-12, read only if above the floor 1e-24), max norm at s = 1:

| reading | rule | candidate |
|---|---|---|
| remainder | q_1 <= 1e-2 in at least 2 of the 3 blocks, and R21(kt 48) >= 5 where d6 is above the floor | 1 |
| unchanged | q_1 in [0.5, 2] in all 3 blocks and R21(kt 48) within a factor 2 of its kt 36 value (0.64, 1.0, 0.98) | 3 (or any cause independent of kt) |
| between | anything else, reported as such with the numbers | none |

Supplementary (registered now): the remainder itself, R_j = F36_j - F48_j, from the m462 vectors and this run: its max norm per block at
j = 0 and j = +-20, and d6(R) against d6(F36). At j = 0: F36 = 2.7e-28 by construction (Newton), so |F48(z66; D66)| is the
kt 36 remainder of the stored plan at D66. The plan was built with a truncation tolerance of 1e-32 (`MMD.planned`; whether R5's plan used it
is not verified here). Consistency arithmetic: if |R36(D66)| <= 1e-20 and d6 at centre 0 is 9.7e-4, then some |R36| >= 1.5e-5 (d6/64)
within |j| <= 3, a growth of at least 1e15 in a step of 3e-6 in D, which as (h/|t*|)^37 needs |t*| to fall by a factor 3.3 and the margin
by 11, so |m'| >= 2e1 (20 times the NaN-edge value). T2's j = 0 value tests the tolerance claim directly.

Control (as m462's): the whole-vector max-norm d6 at centre 0 must rise at least 10x when the j = 0 vector is replaced by ctl's.
If it fails the measurement says nothing. Exit codes: 0 ok (the reading is printed), 3 pipeline (the j = 0 vector is not finite), 4 control, 5 missing or non-finite vector.

## The question on the walk's Delta (answered from arithmetic, no run)

R5's replan cut the valley step by about 1.5x and moved Delta by 6e-23 and 8e-22 (t5). If the remainder is (h/|t*|)^37 and it
shrank by 1.5^37 = 3.3e6 with the replan, the Delta shift is the remainder's whole effect on Delta: at most about 1e-21. The
walk's Delta scatter is 2e-13. So candidate 1 cannot make that scatter: the remainder reaches Delta only through
row_Delta(J^-1) R (Delta's row of the inverse Jacobian), which the replan measured as at most 1e-21 for a remainder of the size
in play. Candidate 1 explains at most the roughness of F off the solution. T2's R_j gives R's size and so row_Delta(J^-1) R's bound. Nothing in the read of
the F path gives the remainder another route into Delta: Delta enters F by omega = 2 pi / Delta and the phase row, both smooth in z.

## Forecast (ranges, written 2026-12-17 15:18 UTC, before the first T1 or T2 computation)

| quantity | forecast | P |
|---|---|---|
| T1 n6.a class, z66 | W 0.40, O 0.20, S 0.15, unclear 0.25 | |
| T1 n6.c and n7.p have n6.a's class | yes | 0.70 |
| T1 z65r n6.a has z66's class | yes | 0.70 |
| T1 n6.a rho(1) | -0.9 .. -0.3 | 0.65 |
| T1 sign pattern (same-sign fraction) n6.a | 0.10 .. 0.40 | 0.60 |
| T2 all 42 evaluations finite, exit 0 | yes | 0.85 |
| T2 per evaluation (4 threads, beside m455) | 80 s (60..110); the kt 36 evaluations took 36..56 s | 0.65 |
| T2 wall, 42 evaluations | 56 min (42..80) | 0.65 |
| T2 user cpu | 5,400 s (4,200..7,000), max RSS 0.7 GB (0.5..1.0) | 0.65 |
| T2 \|F48(z66; D66)\| max | below 1e-26: 0.40; 1e-26..1e-12: 0.30; above 1e-12: 0.30 | |
| T2 primary reading | unchanged 0.50, between 0.30, remainder 0.20 | |
| T2 control passes | 0.80 | |

## T1 result (read 15:25 UTC; code t1.py, output report_t1.out, selftest.out, mut_*.out, t1_results.json)

Planted truth through the same code: white reads W (max |rho - sigma| 0.007), a period-3.7 sinusoid reads O with P = 3.70, a steep smooth growth reads S.
Each mutation (first difference, stride 2, shuffled centres, sine for cosine) fails at least one planted reading. The j = 0 d6 of n6.a reproduces m462's
report.out (9.7297e-4, 2.4040e-3).

| state | block | class | rho(1..6) | same-sign fraction | best single-frequency fit |
|---|---|---|---|---|---|
| z66 | n6.a | W | -0.83 +0.50 -0.23 +0.08 -0.00 -0.05 | 0.156 | P 2.10, rms 0.50 |
| z66 | n6.c | W | -0.83 +0.51 -0.25 +0.11 -0.04 -0.02 | 0.130 | P 2.10, rms 0.48 |
| z66 | n7.p | W | -0.83 +0.51 -0.25 +0.12 -0.05 -0.01 | 0.129 | P 2.10, rms 0.48 |
| z66 | n7.m | unclear | -0.71 +0.39 -0.19 -0.01 +0.21 -0.36 | 0.172 | P 2.35, rms 0.39 |
| z65r | n6.a | W | -0.81 +0.39 -0.06 -0.07 +0.06 -0.01 | 0.204 | P 2.15, rms 0.51 |
| z65r | n6.c | W | -0.81 +0.41 -0.08 -0.06 +0.06 -0.02 | 0.194 | P 2.15, rms 0.51 |
| z65r | n7.p | W | -0.81 +0.41 -0.08 -0.06 +0.06 -0.02 | 0.193 | P 2.15, rms 0.51 |
| z65r | n7.m | unclear | -0.70 +0.40 -0.28 +0.35 -0.38 +0.25 | 0.206 | P 2.15, rms 0.37 |

Reading: in n6.a, n6.c and n7.p, in both states, rho(k) is the binomial stencil's own pattern (white input) and zero beyond lag 6 within 0.12.
No period between 2.1 and 60 j. 97-98% of the normalized d6 power is at periods 2 to 4 j, as white noise has (supplementary, not read).
n7.m is unclear: 3 adjacent entries (302..304) carry 70-84% of its power (participation ratio 5 and 8 of 320), so it is one effective sample
(t1_conc.py, written after the report, not registered).

What this does and does not exclude. The registered arithmetic gave, for candidate 1 with the margin closing at the NaN edge, a phase step of at most
0.145 rad per j (period at least 43 j) and, from the size of d6 against F's size, a period of at most 16 j. The data show neither: they show no
oscillation at any resolvable period. An oscillation whose phase advances by more than pi per j (an aliased one) would also read W if the advance mod 2 pi
varied from j to j. That needs d arg t*/dD of at least 8.9e4, 22 times the bound, and holds only if the NaN-edge slope is the margin's. T1 therefore
excludes a slowly or moderately turning remainder, not a fast aliased one. T2 does not depend on that assumption.

## T2 pilot (15:21 to 15:24 UTC; log eval.log, chk_k0_kt36.log, chk_k0_kt48.log)

| run | |F| max | sec | vector |
|---|---|---|---|
| k0 at kt 36 through dscan68.py | 2.7447e-28 | 48 | bit for bit m462's k0 (pipeline and glue check) |
| k0 at kt 48 | 1.6507e-27 | 66 | differs from kt 36's (kt reached the solver); max RSS 0.55 GB |

Glue: `dscan68.py` = m462's `dscan.py` plus `meta["kt"] = KT`, the output paths and the default vecdir (`dscan68.diff`, sha256
834f9769750ce478c1af63c158d6571f2b3ada1e0c81839b8340263e046f840c; dscan68.py 7a9dc47891c2d7ac25b1c871c95d35c2082aa8f361aafd5d3bc1876c78dc0093).
No code of the solver changed. Forecast scoring of this row at the end.

Observation made after the pilot, so post hoc: R(z66; D66) = F36 - F48 = at most 1.9e-27 at j = 0, where the rough part of F at the neighbours is
3e-5 per evaluation. That is the registered consistency arithmetic's case (|R36(D66)| below 1e-20): if the rough part were the kt 36 remainder,
it would have to grow by at least 1e15 within 3 steps of 2^-20 in D. T2's R_j at j = +-1 is the direct test. The primary reading is not changed by this.

## Post-hoc observations while T2 runs (15:29 UTC; none changes a registered rule)

1. R_j = F36_j - F48_j (rj_first.out, first evaluations): max|R| is 1.65e-27 at j = 0 and +-1, and 2.0e-27 at ctl, at every j so far, while
   |F| is 1.56e-2 at j = +-1 and the rough part is 3e-5 per entry. The kt 36 remainder is 1e-22 of the rough part: candidate 1 does not make it.
   This is the registered consistency arithmetic's case, now measured at j = +-1 and not inferred from j = 0.
2. T2's unchanged reading does not separate rounding from other kt-independent causes: the first 36 orders of each step are computed by
   the same operations in the same order at kt 36 and kt 48, so their rounding is bit for bit shared. This was stated as "3 (or any cause independent of kt)".
3. m460's stored `mut` vector (z66, kt 36, D = D66 + 2^-40) lies 8.4e-10 off the smooth line F(D66) + slope 2^-40 (t2_mut40.py, t2_mut40.out;
   slope from j = +-1), against 3e-5 per entry at 2^-20 and a slope-noise bound of 1.4e-11. So the rough part is not the full 3e-5 at
   ulp-scale spacing (as dd rounding noise would be), and it is not zero at 9e-13. Single point: one D, one z. If the rough part were a sinusoid of
   amplitude 3e-5, 8.4e-10 at 9.1e-13 would mean a period of about 2e-7 in D (0.2 j; aliased at 2^-20). Not a measurement of a period.

## T2 result (2026-12-17 16:09 UTC; code t2.py, output report_t2.out, t2_results.json, selftest and mutations t2_selftest.out, t2_mut_*.out; supplementary rj_all.py, rj_all.out)

**Exit code 4: the registered control failed, so by the rule written above the registered reading says nothing.** The printed reading is "unchanged"; it is void.

| item | value |
|---|---|
| evaluations | 42 at kt 48 (the pilot's k0, ctl, 40 line vectors), all finite, 29,441 entries each; kt 36 vectors are m462's, bit-identical reproduction of k0 checked in the pilot |
| d6 of n6.a, n6.c, n7.p, n7.m, n7.c, n8.p, n8.c, strides 1, 2, 4, max norm | kt 48 equals kt 36 to the 4 digits printed in every block and stride (q = 1.000) |
| R21 kt 36 / kt 48 | n6.a 0.64 / 0.64, n6.c 0.999 / 0.999, n7.p 0.978 / 0.978 |
| control (registered, whole-vector max-norm d6 must rise 10x with ctl) | rises 1.05x: FAILS. m462's report.out has the same line, 1.05x on the same ctl vector (kt 48 base 9.7297e-4) |
| entry-level control (not the registered one) | the entry (n5.a, 29) of the largest increment rises x1.4e19 (its base d6 is at the floor): the code sees a planted increment where the rough part is not |

Why the registered control fails. ctl's largest increment in F is 8e-6, so 20 times that, 1.6e-4, enters d6, which is below the rough part's 9.7e-4 that
dominates the whole-vector max norm. The control cannot fire at a level below the signal it is meant to bracket. m462's report.out showed this on the same
vector before I registered "as m462's" and forecast that it passes (0.80): that forecast was a miss, made without reading m462's control line.

Supplementary R_j = F36_j - F48_j (registered as supplementary, not a function of the control; rj_all.out):

| block | max over 42 vectors of \|R\| | d6(R) at j = 0 | d6(F36) at j = 0 |
|---|---|---|---|
| n6.a | 1.4e-27 | 2.1e-27 | 9.73e-4 |
| n6.c | 5.6e-30 | 1.1e-28 | 5.77e-8 |
| n7.p | 9.8e-28 | 1.3e-28 | 3.95e-7 |
| n7.m | 1.0e-30 | 5.2e-31 | 9.14e-13 |

Max |R| over every entry of every vector is 2.0e-27 (at ctl). |F48(z66; D66)| = 1.65e-27 against 2.7e-28 at kt 36. Reading by the supplementary rule: the kt 36
remainder is at most 2e-27 at all 41 values of D and at ctl, 22 orders below the rough part (d6 9.7e-4, about 1e-5 per entry), so **candidate 1 does not make
the rough part**. The registered consistency arithmetic needed a growth of R by 1e15 within 3 steps; R is at most 2e-27 at every j.
This statement uses R itself, which can fail (it resolves 1.7e-27: R is nonzero, kt reached the solver; the kt 48 evaluations took 64 s against 36 to 56 s at kt 36,
as 48 against 36 orders predicts), and it needs no control on d6. It does not say the truncation of kt 48 itself is small beyond orders 36..47 (those terms are at most 2e-27, and a
convergent series does not turn up after that; not proven here).

What T2 does not do (stated in the registration, repeated). The first 36 orders of each step are computed by the same operations in the same order at both kt, so their
rounding is bit for bit shared and drops out of R. T2 therefore cannot tell dd rounding (candidate 3), 1/W0 or 1/V0 at step starts (2), Tilt::covers (4) or n1 (5) apart.
It excludes only the truncation.

Answer to t5's question on the walk's Delta. Candidate 1 cannot make a Delta jitter of 2e-13. R5's replan cut the valley step by about 1.5x and moved Delta by 6e-23 and 8e-22;
a remainder falling as 1.5^37 = 3.3e6 puts at most about 1e-21 into Delta. T2's R is at most 2e-27 in F, so even through a Jacobian-inverse gain of 1e6 it moves Delta by at most 2e-21.
The remainder is now measured and does not reach the rough part in F either, so it explains neither the rough F nor the Delta scatter. Whatever makes Delta jitter at 2e-13 is another cause:
(2), (3), (4) or (5), or something outside the F path (the Newton step, the replan's own consistency, the stored states).

Post hoc, from stored data only (t2_mut40.out, rj_all.out, m460's report; not registered). The rough part's amplitude as a function of the D step:

| step in D | quantity | value |
|---|---|---|
| 9.1e-13 (2^-40, m460 mut) | max entry of F(mut) - [F(D66) + slope 2^-40], n6.a (slope from m462 j = +-1) | 8.4e-10 (smooth change 1.5e-8; slope-noise bound 1.4e-11) |
| 9.5e-7 (2^-20) | d6 max, n6.a, m462 | 9.7e-4 |
| 1.9e-6 (2^-19) | d6 max | 6.2e-4 |
| 3.8e-6 (2^-18) | d6 max (m462 s = 4; m460 series d 5.5e-4) | 5.5e-4 |
| 7.6e-6 (2^-17) | d6 max (m460 series e) | 9.0e-4 |

The roughness is saturated (no step dependence, ratios 0.64 to 1.6 where a smooth F gives 64) from 1e-6 to 8e-6, and is a few 1e4 times smaller at 9e-13. So its decorrelation
length in D lies between 1e-12 and 1e-6. That is not dd rounding noise as white at the ulp (it would be the same size at 9e-13), and not smooth. One point at the small end: it fixes no
exponent and does not separate a continuous nowhere-smooth function from a fast oscillation (an amplitude of about 3e-5 with a period of about 2e-7 in D would give 8.4e-10 at 9.1e-13, and would look white at 2^-20).
T1's reading of no resolvable period is consistent with both. A scan of F at D66 + k 2^-s for s = 24, 28, 32, 36, 40 and one ulp (about 7 evaluations at kt 36, about 6 min) would map it; it is a new evaluation and is not run (asked in the report).

## Forecast scored (T1 and T2)

| quantity | forecast | outcome | score |
|---|---|---|---|
| T1 n6.a class, z66 | W 0.40 | W | hit |
| T1 n6.c and n7.p have n6.a's class | yes 0.70 | yes | hit |
| T1 z65r n6.a has z66's class | yes 0.70 | yes | hit |
| T1 n6.a rho(1) | -0.9 .. -0.3, 0.65 | -0.83 | hit |
| T1 same-sign fraction n6.a | 0.10 .. 0.40, 0.60 | 0.156 | hit |
| T2 all 42 finite, exit 0 | yes 0.85 | all finite, exit 4 | MISS (control) |
| T2 per evaluation | 80 s (60..110) | mean 64 s (59..73) | hit |
| T2 wall, 42 evaluations | 56 min (42..80) | 43.9 min (main run, 41 evaluations) | hit |
| T2 user cpu, max RSS | 5,400 s (4,200..7,000), 0.7 GB (0.5..1.0) | 4,255 s (42 evaluations), 0.565 GB | hit (cpu at the low edge) |
| T2 \|F48(z66; D66)\| max | below 1e-26 0.40 | 1.65e-27 | hit |
| T2 primary reading | unchanged 0.50 | unchanged, void by the control | hit as printed, void by the rule |
| T2 control passes | 0.80 | fails, as m462's did | MISS |
