# #1206 Amendment 9: the cut formula as two pieces joined over D 6 to 12 (criteria, written before any fit)

Written 2026-12-06 00:40 UTC by t5 on Nathan's word ("register and do 1206"), before `split_a9.py` exists or any A9 fit runs.

## Why

At K 48, one Chebyshev series in zeta cannot hold both ends of the D range. A7 (without the full solves of D 100 to 206)
predicts the new solves at D 3.028 and 3.026 to 0.22 and 0.31 sigma, but misses D 125 by 1.07e-17. A8 (with them) misses
D 125 by only 6.8e-19, but misses D 3.026 by 7.1 sigma. Each end costs the other terms. A9 gives each end its own fit and
joins them where both have dense dd rows of sigma 1e-15 to 3e-14. The bottom piece is a series in zeta, which near D = 3 is
a series in sqrt(D - 3), the variable of the README's low-D formula. The top piece covers zeta in [0, 0.462].

## Data and code

- Rows: A8's, unchanged. Tables at main 36a689988, `step1/tilted_points_a7.csv` (11 tilted rows), floor 1e-25, n_s -18.2,
  D read exactly (`D_READER=exact`), every row in (the seven formerly excluded direct rows included, as A8). 1292 rows.
- Code: `hp/formula_cut_refit.py` at main 92b0a8124 (`load_rows`, `basis`, `System`, `indices`; the radius guard of
  a473d329d), 256 bits, called from `a9/split_a9.py`. No change to the fit itself.
- Bottom piece B: the rows with D <= 12 (90 rows), its own K_b.
- Top piece T: the rows with D >= 6 (1232 rows), its own K_t.
- Overlap: the 30 rows with 6 <= D <= 12, in both.
- Joined formula: Delta_B for D <= 6; Delta_T for D >= 12; between them (1 - w) Delta_B + w Delta_T with
  w = t^2 (3 - 2t), t = (D - 6)/6.

## Selection of K (per piece; fixed now, no other choice is scored)

- Candidates: K_b in {8, 12, 16, 20, 24, 28, 32}; K_t in {32, 40, 48, 56, 64}.
- Held-out sets, as in A7: for B, H_t, the four lowest tilted D (3.031 to 3.033); for T, H_d, the nine direct D of
  `HELD_D_EXPECTED` (263 to 20000).
- For each K, a held-out fit (the piece's rows minus its held-out set) and a final fit (all the piece's rows).
- Selected K: the smallest K where all of these hold:
  - (a) the held-out fit's max |z| on the held-out set is <= 3.5, with z = r / (sigma sqrt(1 + v)), as `formula_cut_refit`;
  - (b) the final fit's max |r|/sigma is <= 3.5;
  - (c) for T only: |Delta_inf - ladder| <= E (7.8e-25), with Delta_inf = sum (-1)^k c_k.
- If no K passes, the piece has no selected K, and A9 has no verdict.

## Scores (the selected K only; every number reported against A7 and A8)

| id | what | pass | A7, A8 for reference |
|---|---|---|---|
| S1 | the bottom: the joined formula at the new M 320 solves D 3.028 and 3.026 (dh610, raw I1153-dh610/march, ff85db2da), and at D 3.024 if its value is in raw before the scoring run; none of them is in any fit | \|miss\| <= 1 sigma (model3x: 9.52e-9, 1.50e-8, 2.37e-8) at each | A7 0.22, 0.31 sigma; A8 3.2, 7.1 sigma |
| S2 | the gap: T at K_t with D 100 left out, and separately D 150, predicts it; T at K_t predicts D 125 (win2's full solve, 1.725192875903834132783473442032952030701, in no fit) | \|miss\| <= A8 K 48's at each: 3.681e-17 (D 100, leave-one-out), 3.029e-19 (D 150, leave-one-out), 6.755e-19 (D 125) | A7 at D 125: 1.074e-17 |
| S3 | the seam: B and T on 61 equally spaced D in [6, 12] | max \|Delta_B - Delta_T\| <= 3 x the largest sigma of the overlap rows | |
| S5 | the top's limit | \|Delta_inf(T) - ladder\| <= E | A7 -6.7e-26 |

**A9 is proposed for main only if S1, S2, S3 and S5 all pass.** Otherwise A7 stays in main and A9 is reported. The
new solves of D 74, 78, 92 and 120 (win2) are scored when they land, against A7, A8 and A9 alike, and decide nothing here.

## Planted check (before the real scores; it can fail)

Truth: the A7 K 56 formula (`hp/data/formula_cut_refit_ns-18.2_K56_allrows.json`) at each row's exact D. Data: the truth
plus sigma N(0, 1) per row (numpy default_rng, seeds 1, 2, 3). The same split pipeline, the same selection rule. At the
selected K of each seed, the joined formula's error against the truth must be within the S1 bars at D 3.028 and 3.026, and
within the S2 bars at D 100, 125 and 150 (without leave-one-out: the truth is known everywhere). S3 must pass on each seed.
If a seed fails, the real run is reported with no verdict.

## Controls (each must fail its check; kept runnable as `split_a9.py --mutate=...`)

- `seam`: c_0 of T shifted by 1e-12. S3 must fail.
- `kb4`: K_b forced to 4. The planted check's S1 bars must fail.
- `shift100`: D 100's value shifted by 1e-15 before its leave-one-out. Its S2 miss must exceed the bar.

## What it is not

A9 keeps every row's sigma as given. It says nothing about D below 3.024 or about Delta(3). The K 56 - K 48 spreads of A7
and A8 are spreads over fit choices, not bounds, and so are A9's piece spreads, which are reported for each piece at
K and K + 8.
