# REPORT: independent review of B_chain.md section 17 (#366)

Started 2026-12-23 03:15 UTC, finished 04:10. Branch wip/i366-review17 in ~/w366u, based on 5e93c958d. Patches in ~/out366u/patches/.

## Verdict
**Section 17 holds with gaps; nothing is false.** Lemma L' and Theorem F' are confirmed numerically by code that shares nothing
with b5_labelflow/b5_flow/b5_label/b5_jump, and the joint arithmetic is exact. Open: (1) lemma S's domain D (Im z >= 0, radius
R+ sin(3 pi/4 - arg z)) does not contain the Cauchy discs: 6 of the 111 panels of F' leave it (panels 95-97, 108-110), panel 96
(the last ray panel) has a largest admissible disc of 0.84 h < h, and the discs of L' and of the last arc panels cross the
real axis, where Y+ is not bounded by lemma S (author's note says "assumed symmetric"; conjugation gives Y-, not Y+). The tube is
2.7e-16, so no number moves. (2) text slip: the second term of the b-mode bound lacks 1/sin(phi); the code has it. (3) the quoted
split of the 5.00 sums to -5.01; the last item is -1.21.

## Commits (git log 5e93c958d..HEAD)
1b02df5c b5_flow_review: formal series, label transport, domain check (WIP); 98012c8f b5_flow_review: check Lemma L' and Theorem F'
independently; 9c1a1255 b5_flow_review: compare the slow components with the record; f8f44bcd proof: B1_flow_review.md, an independent
review of section 17; b9565d19 proof: B1_flow_review.md fits 120 lines; exempt the review script. Also edited, outside the task's
file list: solver/proof/check_la_sites.py (one entry in REVIEW, required for its exit 0), SOFTWARE.md (make_doc_index.py write).
Records added: solver/proof/b5_flow_review_label.json, b5_flow_review_flow.json. Raw grids (grid.npz) and logs stay in ~/out366u.

## Commands (from solver/proof; exit code, decisive line; logs in ~/out366u/final and ~/out366u/runs)
| command | exit | decisive line |
|---|---|---|
| series --N=40 --check | 0 | max relative difference to fixed_point.setup 2.9e-55 |
| label | 0 | mine 0.06059 against eps_flow 0.08568 (ratio 0.707); P 2.74e-6 <= 2.80e-6, C 1.03e-9 <= 1.04e-9 |
| label --z0=1e-4,5e-5,2e-5,1e-5 (runs/) | 0 | 0.060583, 0.060587, 0.060771, 0.060884 |
| label --ustar=0.0091 / 0.0085 --z0=0.0001 | 0 | 0.060020 / 0.056490 against stored 0.060019 / 0.056489 |
| label --mutate=dropP --z0=0.0001 | 1 | 0.101 > eps_flow |
| label --mutate=sign --z0=0.0005 | 1 | not finite |
| flow --cache=grid.npz --json=flow.json | 0 | true worst case 856 (ratio 0.049 to the record's 17405); my majorant 46794 |
| flow --mutate=forcex100 / fastsign | 1 / 1 | true flow exceeds x_end |
| domain | 1 | 6 of 111 panels outside D; panel 96 at 0.84 h |
| domain --sym | 1 | 3 panels (95-97) |
| domain --zmax=0.0075 | 0 | 92 panels checked, 0 outside |
| joint | 0 | ln n0 degree threshold 79.564 -> 79.60; ln C7 58.301; split -5.018 |
| joint --mutate=exp | 1 | ln C_E does not follow |
Finer grid (dU 0.5, dth 0.005): worst-case sum 856.1 (runs/flow_fine.log), panel dU = 3 against 6: identical to 6 digits.
Lints from the root: wrap_prose.py --since origin/main 0, proof_status_lint.py 0, check_links.py 0, make_doc_index.py check 0, check_csv_makers.py 0;
check_la_sites.py (solver/proof) 0 after the REVIEW entry (1 before it).

## Not done
Forcing constants beyond sampled maxima (R_C 3.33 vs 3.446, T_F 3.91 vs 4.264, R_Phi 43/harmonic vs 110.6), Lemma 3's residual, B8/LC/J, lemma S,
B7's Krawczyk test, K_f against X, the polydisc derivative; flow at the box centre only; the label's z0 -> 0 limit known to 3e-4 only (oscillating
start error). The b-mode is slaved (V_theta = 2 z Xi), not integrated at n = e^80. No second implementation of the transport enclosure (mine is numerical).
The blind part was not fully blind for F': a grep for bold lines printed its proof (disclosed in blind.md).

## Wrong in the notes
B_chain.md 17.3: the second b-mode term lacks 1/sin(phi). 17.1: the split of the 5.00 (-1.20 should be -1.21; quoted sum -5.01).
17.5 (and 17.2's proof): discs "inside lemma S's domain |z| <= cover" is not what D is. Not edited.

## Proposed findings row (status word: numerical evidence)
#366 review of B_chain.md section 17: independent transport gives ||R~|| = 0.0608 +- 0.0003 against eps_flow 0.0857, true worst-case flow sum 856 against 17405, n0 = e^79.60 and C7 = e^58.301 reproduced; open: Cauchy discs of F' (6 of 111) and L' leave lemma S's domain. Numerical evidence; second implementation of the numbers, gap in a hypothesis.

## Proposed issue comment
Review of section 17 (#366) is in proof/B1_flow_review.md, script solver/proof/b5_flow_review.py, branch wip/i366-review17. Verdict: holds with gaps, nothing false.
My own transport gives ||R~||_inf = 0.0608 +- 0.0003 at u* = 0.00919681 (bound 0.0857, ratio 0.71; it reproduces the stored 0.060019 at 0.0091 to 1e-6).
My own linearized flow at n = e^80 stays below the record's x at 41 points (worst case sum 856 against 17405), and ln n0 = 79.60, ln C7 = 58.301 follow
from C_E = e^67.953. Open: lemma S's domain D is in Im z >= 0 and has radius R+ sin(3 pi/4 - arg z); 6 of the 111 Cauchy discs of F' leave it (panel 96 cannot hold
its panel in D at all, 0.84 h), and the discs at arg z <= 0 need Y+ below the axis. No number should move (tube 2.7e-16); the fix is smaller panels and a lemma S below the axis.
Also: the second b-mode term in 17.3 lacks 1/sin(phi) (code has it); the split in 17.1 is -5.02, not -5.00.
