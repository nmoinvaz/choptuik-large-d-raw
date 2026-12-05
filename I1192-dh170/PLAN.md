# I1192 PLAN: c13 below D 67.74, written 2026-12-05 06:07 UTC on dh170, before the first run of this folder

c(K, D) = Delta(kfreeze K) - Delta(no cut), the exact sum of the four parts of the quad-double polish (hp/qd_window.py --mode full,
all harmonics of p1 free for "no cut"). Chain per node: stored double-double state -> kf 13 -> kf 17 -> kf 21 -> no cut, each stage
from the previous stage's polish (chain.sh). The no-cut stage is chained from the kf 21 polish because a direct release stalls at D 73
(#1176 B8b). Nodes (stored states): D 10.0, 25.0797, 40.0201, 55.0351, 60.3063 (up_D10, up4_D25, up7_D40, up10_D55, up14_D60.3063).
Tags: k13_Dn, k17_Dn, k21_Dn, kn_Dn (n = 10, 25, 40, 55, 60); controls at D 40 below.

## Bars (each can fail; none is loosened after a run)

- B0: a record is a measurement only if conv and |F| <= 1e-50. A stage that fails stops its node, is listed, and is not replaced by a
  looser run. A node without its no-cut stage has no c13 (its kf 13 - kf 21 difference is quoted as c13 - c21 and said so).
- B1, which system the stored row is on: the kf 13 stage's first step dDelta against the stored state. |dDelta| <= 1e-16 reads
  "the stored row solves the kf 13 system". D 10 and D 25: also ks_D10, ks_D25 (kf -1 straight from the stored state; |dDelta| <= 1e-16
  reads "the stored row solves the no-cut system"). Pilots (I1176 rec_D10, rec_D40, rec_D60): kf -1 at D 10 2.8e-29, kf 13 at D 40
  7.0e-22, at D 60.306 -3.4e-18.
- B2 order: |c13| > |c17| > |c21| at each node whose chain ends, and |c21| <= 1e-22. (D 68-73: c17 -6e-20,
  c21 3.6e-24 to 4.0e-24.) A node where c21 > 1e-22 stays in the table with the c21 as its error.
- B3 plant at D 40 (extras.sh p13, p21): R3 first, a kf K polish of the kf K polish reproduces it to 1e-24 (r3_13_D40, r3_21_D40);
  then +S added to Delta of that polished state (S = 1e-15, 1e-18, 1e-21; 1e-18 is 1e-3 of the predicted c13) and polished at the same kf.
  Recovered iff B0 and |Delta(planted polish) - Delta(polished state)| <= 1e-24. Required for the table: S = 1e-18 recovered at kf 13 and at
  kf 21. A size not recovered is reported with its |F|; no looser bar. The no-cut system's plant is not run (declared, not measured).
  Control that it can fail: dd_cut.py --selftest, a polish that returns its input (Delta = start + S) reads "not recovered", one that
  returns the polished Delta reads "recovered".
- B4 route at D 40 (extras.sh route): the kf 21 Delta from 13 -> 15 -> 17 -> 21 (rt21b_D40) against 13 -> 17 -> 21 (k21_D40): |diff| <= 1e-24.
  Controls: dd_cut.py --mutate=route (route 2's Delta +2e-24) exits 1; kf 17 against kf 21 of the same D (differ by ~|c17|) must fail the bar.
- B5 interpolation (F1 style, leave one out): the piecewise-linear c13(D) through the nodes without D 25, without D 40, without D 55,
  read at the left-out node. Bar: |read - measured| <= 0.2 c13(measured). Above 0.3 c13 the table is the nodes only and between them
  the err carries the spread. The spread is an estimator range over the leave-one-out reads, not an enclosure.
- B6 families: the dd family (kc 414-420) at D 60.3063 against the pin family (kc 146) of #1176: c13 there measured 1.042497e-15 at
  D 67.742203, slope -2.157e-17 per D (D 68-70.1146). The continuation to D 60.306 is 1.203e-15. Bar: measured within 10% of it.

## Predictions (written now)

| D | continuation of the #1176 line (1.0425e-15 at D 67.742, -2.157e-17 per D) | prediction and its basis | a miss is |
|---|---|---|---|
| 60.3063 | 1.203e-15 | 1.2e-15 +-10%: same system, slope held (B6) | outside 1.08e-15 to 1.32e-15 |
| 55.0351 | 1.317e-15 | 1.3e-15 +-15% | outside 1.12e-15 to 1.51e-15 |
| 40.0201 | 1.64e-15 | 1.6e-15 +-25%; README: "about 1e-15 from D 40 to 60" | outside 1.2e-15 to 2.0e-15 |
| 25.0797 | 1.96e-15 | 0 < c13 < 2.0e-15; no basis for a value (the row is solved without the cut) | negative or above 2.0e-15 |
| 10.0 | 2.29e-15 | |c13| < 5e-16; the issue says the line cannot hold to D 10 (no basis for a value) | above 5e-16 |

c17/c13 about -6e-5 to -3e-3 and c21 at most 1e-22 at each node (B2). The stored rows at D 40, 55, 60.3 sit on the kf 13 system, so
stored - Delta(no cut) = c13 to the dd rounding (B1); at D 10 and 25 they sit on the no-cut system, offset 0.
Cost: 20 chain stages at about 100-450 s, 6 plants, 2 re-polishes, 3 route stages, 2 ks stages = 33 runs, about 1.8 job-h (the issue's
1.2 job-h had no no-cut stages, plants or route stages); 4 jobs of 2 threads under nice 10, 30 to 40 min wall.

## After the runs

1. dd_cut.py reads the records: the table hp/data/freezing_cut_dd.csv (D, c13, c15, c17, c21, Delta13, Delta_none, stored offset, source),
   with --verify, --selftest and --mutate (as hp/freezing_cut.py). Between the nodes the c13 is piecewise linear; D 60.3063 to 67.742 is
   the bridge to the pin family's value (labeled, no dd state there; the 342 rows of D 61.03-67.77 are not used in the fits).
2. The err proposal (PROPOSAL.md): the measured c13(D) in place of 2e-15 for the rows solved on the kf 13 system, with its kind named
   (a difference of two converged polishes at a node: B0 and the route/plant bounds; between nodes the B5 spread; the resolution part of the
   "check" is not a cut and is not lowered by it). The effect on track C is a what-if with the planted-truth controls of hp/track_c.py's
   checks, quoted only from files in the folder.
