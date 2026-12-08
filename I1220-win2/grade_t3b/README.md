# I1220-win2/grade_t3b: t2b's independent grade of the #1220 loop (127 full solves, D 75-215), from the stored files

Machine win2 (agent t2b, terminal t3b). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1220. Ordered by t5 on 8 Dec as the independent
check of loop/grade (summary.tsv). No solve was run. The grader was run on the live clone's run folders and again on this pushed copy
(origin/main edb05e127): every output below is byte-identical.

Result: 127 graded, 121 pass every rule, 6 fail B3 alone (D 166, 167, 170, 171, 172, 176). **No D differs from summary.tsv**
(diff_vs_summary.txt: Delta and err_sum strings, jump iterations, and the set of failed rules, G left out of theirs).

| rule | what the grader reads | outcome over the 127 |
|---|---|---|
| R2 | jump.log: converged line, count of `it N: \|F\|` lines <= 3 | all pass (2 or 3 iterations) |
| R3, B2c | ks_gate.log: `gate ks N` line, last residual change <= 1e-64 | all pass (largest 3.96e-65, D 120) |
| G | jump.log: start Delta minus converged Delta | all pass (largest 0.47 of its limit), see below |
| S2 | rls/rls.log and rls13/rls.log: `hH outer K: target`, steps = max K + 1, limits 5, 5, 4, 4, 6 (typed from criteria.md) | all pass |
| S3 | run.log: `rls h5-h11 rc 0`, `rls h13 rc 0`, `tail rc 0`, `end` | all pass |
| B1 | record Delta against grid146.csv, E; only where a row exists | 55 D graded, all pass at 0.06 to 0.26 of E; 72 skipped (D < 146 or no row) |
| B2a | record F_final <= 1e-48 (the tail's last jsonl F is printed beside it) | all pass |
| B2b | run.log `kstar rc 0` | all pass |
| B2d | record err_xcheck_M / err_sum >= 0.5 | all pass |
| B3 | record err_sum <= 1e-19 | 121 pass; 6 fail (1.1e-19 to 1.5e-18) |
| X1 | record Delta against the final state's npz (sum of the eight double parts, exact, mpmath) <= 1e-39 | all pass |
| X2 | err_sum against the sum of the eight err terms in the record, 1e-12 relative | all pass |
| X3 | record err_xcheck_M against the absolute first-step dDelta_full of the tail's h13 (tail/release_ls.jsonl) | all pass |

G is the one rule that needs a definition. The chain state is the guess, so by construction its distance cannot be bounded in
advance (D 74 and D 78 start 1.9e-8 away, D 125 1e-13, D 120 5e-13). My rule: |start distance| <= 10 x the median |start distance| of
the four nearest other D of the loop. It reads the loop's own neighbors, so a shift common to all D would not fire it. I chose it after
seeing the distances (2.3e-16 to 8.9e-8), because no fixed bound lets D 78 pass and the x1e3 control at D 120 fire. Say so when quoting it. G is not registered: the rule was chosen after seeing the distances, so a G pass is not a pre-registered result.

Controls (controls.txt, rc 0 only if all fire; each mutates one input in memory and must fail its rule at D 78, 92 and 120):

| mutation | rule that must fail | D 78 | D 92 | D 120 |
|---|---|---|---|---|
| outer steps + 3 | S2 | fires | fires | fires |
| F x 1e20 | B2a | fires | fires | fires |
| err_sum x 1e3 | B2d | fires | fires | fires (B3 too) |
| start distance x 1e3 | G | fires | fires | fires |
| jump iterations + 3 | R2 | fires | fires | fires |

err_sum x 1e3 fails B3 only where err_sum > 1e-22; of the three, only D 120 (1.7e-19). The statement "err_sum x 1e3 fails B3 and
B2d" (criteria.md line 158 for D 100, results.md and the post for D 74) holds for B2d alone where err_sum is below 1e-22 (D 74, 78,
92, 100); at D 120 and D 125 both fire. Not changed here.

## What the two graders share

* The files: record.jsonl, jump/, rls/, rls13/, tail/, run.log of each D folder (written by the run and by make_records_win2.sh), grid146.csv.
  The record's err fields are the producer's; X1 to X3 test the record against the run files, B2d and B3 take err_xcheck_M and err_sum from it.
* The rules: criteria.md sections 16 to 27, whose thresholds I typed in (S2's limits come from the text, not from D150.0_chain_rls13).
* The author. I wrote grade_below216.py and grade_1220b.py, which t5's grade_loop_1220.sh calls. This grader imports, copies and
  executes none of them (nor the .sh). I read grade_below216.py and the .sh once for the file locations and the summary.tsv format. The
  regular expressions for the log lines are written again but match the same lines. So it finds a coding error or a wrong file, not a
  wrong definition of a rule.
* Libraries: numpy 2.5.4, mpmath 1.3.0, Python 3.14.10.

## Two findings (reported, nothing fixed)

1. Their G line is empty: loop/grade/grade_D*.txt compare the start distance with a predicted 1.0 and a limit of 10, so it cannot fail below
   10, and G is left out of summary.tsv's FAIL list. The G above is the working version.
2. err_xcheck_M is the first-step dDelta_full of the tail's h13 (X3 passes for all 127). Its basis text says the h13 re-converge "moved
   Delta by this". The saved states moved Delta by less: the h13 states of rls13 (M 32) and tail (M 48) differ by 1.1e-7 to 0.08 of err_xcheck_M
   (measures.tsv, column h13_realized_shift; D 92: +4.24e-26 against 2.41e-23, which is also the record's per_harmonic h13 change). So err_sum is
   conservative on this term, and the sentence is not what the files show.
   Per D: xcheck_M.csv (first step, term, err_sum, saved-state shift, ratio; xcheck_t3b.py). The term over err_sum is 0.862 (D 85) to 1.000 and 0.997 or
   more at 111 of 127 D. Dated notes: I1220-win2/README.md and I1177-win2/below216_records/README.md (8 Dec 2026); make_records_win2.sh states the basis
   correctly for records made from now on; the pushed records and the tables keep their values.

## Files

* grade_t3b.py: the rules; `python grade_t3b.py RAW GRID [--d=...] [--mutate=steps|F|err|guess|iters]` prints one report.
* run_t3b.py: `python run_t3b.py RAW GRID OUT [delta_all.csv]` grades every D of RAW/loop/grade/summary.tsv, diffs against it, writes OUT.
* xcheck_t3b.py: `python xcheck_t3b.py RAW GRID xcheck_M.csv` (same readers as grade_t3b.py); xcheck_M.csv: the output for the 127 D.
* controls_t3b.py: `python controls_t3b.py RAW GRID controls.txt`.
* summary_t3b.tsv (same columns as summary.tsv), grades.txt (every rule of every D), diff_vs_summary.txt, measures.tsv (start distance, steps,
  err_sum, F, realized h13 shift), chain_row_compare.txt (direct minus the chain_fit row of hp/data/delta_all.csv at D 74 to 215, with its err:
  124 rows, the largest 0.32 of err), controls.txt.

Run from any directory with `PYTHONUTF8=1 python -I -B ...` (RAW = a clone's I1220-win2, GRID = I1177-win2/step3/plan_below216/grid146.csv of the raw tree).
