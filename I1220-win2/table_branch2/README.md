# I1220-win2/table_branch2: the gates of branch wip/i1220-tables (code repository, from main 191bf113, head c6b821ad)

Machine win2 (terminal t3b). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1220 (task of t5, order of 8 Dec 2026).
Pinned raw tree: raw-pinned-i1177 (below216_records at 8b9bc74b1, ladder_records at 27dcc3422 with D 32000), run by `hp/update_delta.py`.

## Commit 1 (263bab84, pushed 20:28:55 UTC): the 118 full solves of D 74 to 215, D 32000 held out of the pinned tree

update_delta_c1.log, update_delta_c1.rc (0), cn_c1_default.log (2605 of 2608), cn_c1_full.log (2634 of 2637), cn_c1_self.log
(2608 of 2608 shifted values rejected, 18 of 18 input mutations rejected), cmp_readers_i1220.py (algfit load_points 2254, sing_data 1410,
lam_frontier 190: equal to main's). rc 1 of check_numbers only through three quotes (below).

## Commit 2 (89c8db6c tables, e2ba9808 all_values.csv, c6b821ad notes, pushed 20:49:43 UTC): D 32000 in, band regenerated on 23 records

- update_delta_c2.log, update_delta_c2.rc (0): verify 2545 of 2545 rows equal their sources (4 skips as before: no chain, projector,
  qd_neighbours, one_sided rows), every other --mutate control fires, 220 rows of delta_fits.csv rebuilt.
- table_diff_c2.txt: delta_all.csv commit 1 against commit 2: 1 row added (D 32000, err 1.8e-25), 0 gone, 196 changed, all kind ladder_fit.
  Largest |dDelta| / E: 0.0110 (D 350.0), 0.0109 (D 340.0), 0.0089 (D 320.0), 0.0079 (D 310.0), 0.0061 (D 217.13125).
  The band's own figures (the same move against the unrounded E): rows 0.0108 at D 350.0, checks 0.0095 at D 330, open D 1414 0.0006.
- band22/, band23/, regen22.log, regen23.log, band_regen.py: the eight partitions of the band (band_C2, h1414, h2828, h5657, s13, b9, c7,
  d216_246) by hp/i1087/predict.py + hp/i1087/ladder_band.py. The 22-record rerun (band22) reproduces the committed band exactly
  (211 of 211 rows equal band_old.csv), so the runner is the one that made the committed band. On 23 records all coverage checks pass and both
  controls fire, except D 1414 (rc 1 of h1414, by design as before): T1 80%, T2 79%, T3 70% against the 90% bar (before: 80, 68, 70).
  File's input fingerprint f25c387667c9 equals the table's (export_delta_all.ladder_input).
- notes_numbers.py, notes_numbers.out: every number of notes/LADDER_BAND.md that the band carries, old band against new band, by the formulas
  of check_numbers.ladder_fit_band. edit_notes.py: the 34 exact-string replacements made in the notes (each old string once).
- cn_c2_default.log (2564 of 2608), cn_c2_full.log (2593 of 2637), cn_c2_self.log (2606 of 2608 shifted values rejected, 18 of 18 input
  mutations rejected): the failures are the hard-coded quotes of ladder_fit_band (41 on the old band's values) and the three of commit 1.
  Nothing in check_numbers.py or the README is edited on the branch. check_numbers_notes_quotes.patch (edit_check_numbers.py makes it) updates
  the 20 quotes that follow the notes; cn_c2_patched_default.log: with it 2604 of 2608, the four left being
  1. notes/LADDER_BAND.md "209 rows in all" (327 computed: commit 1's 118 rows enter delta_replaced.csv),
  2. README "7.1×10⁻²⁰ to 3.7×10⁻¹⁸" (7.04e-20 now: README text and check_numbers line 1244 change together),
  3. README line 93 "44 full solves" (163 computed) and 4. "D = 100–5×10⁴" (lowest 74.0).
  cn_c2_patched_self.log: the selftest with it, 2607 of 2608 shifted values rejected (the one not caught is the README-tied smallest E
  of D 216 to 260, quote 2 above), 18 of 18 input mutations rejected.
- cmp_readers_c2.log: the readers equal main's (2254, 1410, 190). figs_c2.log: the eight figures byte-identical to commit 1's, solver_limits.svg
  only in its footer hash.
- make_all_values_c2.log: 2960 rows (Delta l0 2545).

## The 14 check D, direct - fit and its share of E, 22 records then 23

| D | direct - fit (22) | share of E (22) | direct - fit (23) | share of E (23) |
|---|---|---|---|---|
| 216.13125 | -2.37e-19 | 0.0581 | -2.11e-19 | 0.0523 |
| 228.13125 | -4.90e-20 | 0.0355 | -4.37e-20 | 0.0320 |
| 245.63662 | -1.83e-21 | 0.0066 | -1.63e-21 | 0.0059 |
| 253.06821 | -1.21e-22 | 0.0009 | -1.21e-22 | 0.0009 |
| 255.05503 | -1.65e-22 | 0.0014 | -1.64e-22 | 0.0015 |
| 256.56861 | -1.85e-22 | 0.0019 | -1.84e-22 | 0.0019 |
| 258.06797 | -1.96e-22 | 0.0023 | -1.96e-22 | 0.0023 |
| 259.0 | -1.99e-22 | 0.0026 | -1.99e-22 | 0.0026 |
| 259.89944 | -2.01e-22 | 0.0028 | -2.00e-22 | 0.0028 |
| 259.903 | -2.01e-22 | 0.0028 | -2.00e-22 | 0.0028 |
| 263 | -1.93e-22 | 0.0037 | -1.93e-22 | 0.0037 |
| 265.08 | -1.81e-22 | 0.0043 | -1.81e-22 | 0.0043 |
| 267 | -1.68e-22 | 0.0049 | -1.67e-22 | 0.0049 |
| 330 | -1.84e-23 | 0.0846 | -1.64e-23 | 0.0769 |

All fourteen lie inside E before and after (largest share 0.0846 then 0.0769, both at D 330).
