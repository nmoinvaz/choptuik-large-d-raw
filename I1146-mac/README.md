# I1146-mac: per-harmonic Delta shifts of the far points' releases, a stop rule for the M 48 tail, and its controls

Machine: Mac (t5d). Desk work on stored logs: no solver run.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1146

## Input

The release logs (`release_ls.jsonl`, `rls.log`) of the folders named in `make_tables.sh` and `run_stop_rule.sh`, at
this repository's commit `34731316f`. The far points' logs grow, so a later commit gives later stages.

## Reproduce

Python 3, standard library only. Python 3.13.15 and 3.14.5 give identical files.

```
git -C <raw clone> worktree add --detach <dir> 34731316f
bash make_tables.sh <dir>          # far_shifts.csv, ladder_shifts.csv, node_model.out, table_md.out
bash run_stop_rule.sh <dir>        # stop_rule_D*.log, control_*_D*.log, stop_rule_exits.txt
python3 forecast.py <dir> far_shifts.csv > forecast.out
```

## Files

| file | what it holds |
|---|---|
| `release_shifts.py` | per-stage rows from a chain of release folders: steps, outcome, taken, pending, carried, own shift |
| `far_shifts.csv` | the far points D 10000-100000, M 32 and M 48 kept apart |
| `ladder_shifts.csv` | the ladder points D 622-8000, M 48 tail |
| `node_model.py`, `.out` | the patch-error model s_n(D) = A_n w(D) and the pre-registered D 50000 h17 prediction |
| `table_md.py`, `.out` | the Markdown tables posted on the issue |
| `stop_rule.py` | the stop rule and its three controls (`--mutate=slow`, `planted`, `drop_last`); its docstring states the rule |
| `run_stop_rule.sh` | the rule and the controls on each far point with an M 48 tail past h13 |
| `stop_rule_D*.log`, `control_*_D*.log`, `stop_rule_exits.txt` | their output and exit codes |
| `forecast.py`, `.out` | rule (b) at h17 and the cost of dropped stages, for the far points without a completed h17 |
| `live_0203/` | D 50000's h17 outer 0 (read from the running far point at 03:27 UTC on 2026-12-03), its scoring, the stop rule rerun on it, and the outer 1 time band |
| `live_0203b/` | D 50000's h17 released (read at 06:48 UTC on 2026-12-03), outer 1 scored, the stop rule rerun on it |

## Results at 34731316f

The bar is 2.1e-25, the lowest planted bar in `I1098-mac-a/far_calib`, so bar/10 is 2.1e-26. The `ddelta` is 1e-25, the
far points' release setting.

| far point | verdict | stages droppable | time saved |
|---|---|---|---|
| D 10000 | stop after h17 | h19-h23 | 4.2 h measured |
| D 20000 | stop after h19 ((b) fails at h17) | h21-h23 | 0.9 h measured |
| D 50000 | continue (h17 running) | | |

Every control fired:

| control | D 10000 | D 20000 | D 50000 |
|---|---|---|---|
| slow (one decade per two harmonics from h13): continue through h23 | fired | fired | fired |
| planted (measured ratio): stop after h21 in closed form | fired | fired | fired |
| drop_last: the verdict changes or the spread widens | fired (stop after h17 to continue) | fired (stop after h19 to continue) | not applicable: no completed h17 |

## 2026-12-03: D 50000's h17 outer 0

`live_0203/` holds the first record of h17 at D 50000, which finished outer 0 at 03:23:49 UTC. The three files in
`D50000_live_0203/` are copies of the far point's `rls.log`, `nk.jsonl` and `release_ls.jsonl` from
`I1098-mm5/ladder/D50000/tail` as read at 03:27 UTC (the run was alive, outer 1 had started). The other far points' logs are
those of this repository's commit `f35f32e5d`.

```
git -C <raw clone> worktree add --detach <dir> f35f32e5d
bash live_0203/build_root_0203.sh <raw clone> f35f32e5d <new empty dir>       # the input tree
python3 -I live_0203/h17_outer0.py live_0203/D50000_live_0203/nk.jsonl live_0203/D50000_live_0203/release_ls.jsonl
python3 -I live_0203/h17_forecast.py live_0203/D50000_live_0203/release_ls.jsonl
python3 -I live_0203/h17_eta1.py <input tree>
mkdir w && cp live_0203/run_0203/*.py live_0203/run_0203/run_stop_rule.sh w/ && bash w/run_stop_rule.sh <input tree>
```

The last command writes `stop_rule_D*.log`, `control_*_D*.log` and `stop_rule_exits.txt` beside `run_stop_rule.sh`; they equal
the files in `live_0203/run_0203/` byte for byte (rerun from a clean tree on 2026-12-03). The commands' outputs are
`h17_outer0.out`, `h17_forecast.out` and `h17_eta1.out`.

| file | what it holds |
|---|---|
| `live_0203/h17_outer0.py`, `.out` | outer 0's dDelta and own shift against the pre-registered prediction |
| `live_0203/h17_forecast.py`, `.out` | rule (b) at h17 as a function of outer 1's pending; a forecast, not a verdict |
| `live_0203/h17_eta1.py`, `.out` | the outer 1 time band from the stored outer >= 1 target solves |
| `live_0203/h17_eta.py`, `.out` | the earlier ETA to the coordinator, which missed (below) |
| `live_0203/watch_h17_outer1.sh` | the read-only poll of the live `rls.log` for outer 1's target line |
| `live_0203/run_0203/` | the stop rule and its controls on this input |
| `graph/plot_i1146_shifts.py`, `i1146_shifts.svg` | the shift per harmonic release at the three far points, with D 50000's released h17, its pre-registered band and rule (b)'s limit |

The `h17_eta.py` estimate took inner iteration 0's time and scaled it by h15's inner iteration 1 / 0 ratio, 1.088
(7203 s / 6621 s). It gave the end of outer 0 as 05:44-08:11 UTC. The run ended it at 03:23:49 UTC: h17's inner iteration 0
took 23549 s (an 8107 s Jacobian and 2 products at 7721 s) and its iteration 1 took 8086 s (14 products at 578 s), a ratio of
0.343. The cause of the difference is not established; the ratio was taken from one earlier stage.

The graph is drawn with `hp/data_graphs.py` of the main repository (commit `b88ef02a`):

```
python3 -I graph/plot_i1146_shifts.py far_shifts.csv live_0203b/far_shifts_D50000_0203b.csv <hp dir> graph/i1146_shifts.svg d764d4204
```

The last argument is the data commit named in the graph's footnote. The graph is the version after h17's release; the one at
`d2df7c4c9` showed outer 0 only.

## 2026-12-03: D 50000's h17 released

`live_0203b/` holds the record of h17 at D 50000 after outer 1, which ended at 06:39:55 UTC. The three files in
`D50000_live_0203b/` are copies of the far point's `rls.log`, `nk.jsonl` and `release_ls.jsonl` from
`I1098-mm5/ladder/D50000/tail` as read at 06:48 UTC (the run was alive; h19's outer 0 had started). The other far points' logs
are those of this repository's commit `f35f32e5d`.

```
git -C <raw clone> worktree add --detach <dir> f35f32e5d
bash live_0203b/build_root_0203b.sh <raw clone> f35f32e5d <new empty dir>     # the input tree
python3 -I live_0203b/h17_outer1.py live_0203b/D50000_live_0203b/nk.jsonl live_0203b/D50000_live_0203b/release_ls.jsonl live_0203b/D50000_live_0203b/rls.log
python3 -I live_0203b/run_0203b/release_shifts.py <input tree> far_shifts_D50000_0203b.csv 50000:48:I1098-mm5/ladder/D50000/tail
mkdir w && cp live_0203b/run_0203b/*.py live_0203b/run_0203b/run_stop_rule.sh w/ && bash w/run_stop_rule.sh <input tree>
```

The last command writes `stop_rule_D*.log`, `control_*_D*.log` and `stop_rule_exits.txt` beside `run_stop_rule.sh`; they equal
the files in `live_0203b/run_0203b/`. The `h17_outer1.py` output is `h17_outer1.out`. The h19 pre-registration is
`python3 -I live_0203b/h19_prediction.py far_shifts.csv live_0203b/far_shifts_D50000_0203b.csv live_0203b/D50000_live_0203b/rls.log`,
whose output is `h19_prediction.out`.

| file | what it holds |
|---|---|
| `live_0203b/h17_outer1.py`, `.out` | outer 1's dDelta, the stage's move and shift, rule (b) and the time, against the pre-registered prediction |
| `live_0203b/h19_prediction.py`, `.out` | the pre-registration for h19 at D 50000, run at 07:01 UTC, before h19's first number: candidates for its shift, rule (b)'s limit, the end of outer 0 |
| `live_0203b/far_shifts_D50000_0203b.csv` | D 50000's rows from `release_shifts.py` on the live logs (h13, h15, h17) |
| `live_0203b/run_0203b/` | the stop rule and its controls on this input |

## 2026-12-03: D 50000's h19 released at outer 0

`live_0303/` holds the record of h19 at D 50000 after outer 0, whose target solve ended at 13:58:44 UTC. The three files in
`D50000_live_0303/` are copies of the far point's `rls.log`, `nk.jsonl` and `release_ls.jsonl` from
`I1098-mm5/ladder/D50000/tail` as read at 14:07 UTC (the run was alive; h21's outer 0 had started at 13:58:45 UTC). The
other far points' logs are those of this repository's commit `f35f32e5d`.

```
bash live_0303/build_root_0303.sh <raw clone> f35f32e5d <new empty dir>     # the input tree
python3 -I live_0303/run_0303/release_shifts.py <input tree> live_0303/far_shifts_D50000_0303.csv 50000:48:I1098-mm5/ladder/D50000/tail
mkdir w && cp live_0303/run_0303/*.py live_0303/run_0303/run_stop_rule.sh w/ && bash w/run_stop_rule.sh <input tree>
bash live_0303/run_h19_outer0.sh w/stop_rule_D50000.log             # h19_outer0.out, exit 0
bash live_0303/run_h19_outer0.sh w/stop_rule_D50000.log --mutate    # h19_outer0_mutate.out, exit 0 when the control fires
```

`run_stop_rule.sh` writes `stop_rule_D*.log`, `control_*_D*.log` and `stop_rule_exits.txt` beside itself; they equal the files in
`live_0303/run_0303/`. Its `drop_last` control at D 50000 exits 1 (did not fire): h19's fall of 0.83 widened the fit spread, so
dropping h19 narrows it, and the control's test (verdict changes or spread widens) is not met. The threshold is unchanged.

The graph of h19's shift against its band and rule (b)'s limits, and of the falls against D (`graph/i1146_h19.svg`, the numbers
it draws in `graph/i1146_h19.out`), is made by

```
python3 -I graph/plot_i1146_h19.py far_shifts.csv live_0303/far_shifts_D50000_0303.csv live_0203b/h19_prediction.out live_0303/run_0303/stop_rule_D50000.log <hp dir> graph/i1146_h19.svg c63a3dded
```

The last argument is the data commit named in the graph's footnote.

| file | what it holds |
|---|---|
| `live_0303/h19_outer0.py`, `.out` | h19's dDelta and shift against the registered band, rule (b) against the registered limit and the live fit, the outcome, and the end time against each prediction |
| `live_0303/h19_outer0_mutate.out` | the control: with the shift set inside the band every verdict must read OK or pass |
| `live_0303/far_shifts_D50000_0303.csv` | D 50000's rows from `release_shifts.py` on the live logs (h13, h15, h17, h19) |
| `live_0303/run_0303/` | the stop rule and its controls on this input |

## 2026-12-03: is h19's shift at D 50000 the patch's error being removed?

`patch_vs_shift.py` is t5's test of 2026-12-03. The patch is the degree-3 fit in 1/n through D 4628, 5555, 6666 and 8000 whose
values start each far point's tail. Its error without any step is p_k = |cubic − Q4| / |Q4|, where Q4 is the degree-4
interpolation through D 4000 and those four (Q5 adds D 3214; |Q4 − Q5| / |Q5| is the spread over that choice, not an
enclosure). The shift s_k is `release_shifts.py`'s (taken + pending − carried), from `far_shifts.csv` and
`live_0303/far_shifts_D50000_0303.csv`. d_k is the distance of the held value from the released one (relative), from the tail
states at D 50000 and from `harmonics_vs_D_k23.csv` of raw `I1161-mac` at D 10000 and 20000. A stage that took no step leaves the
held value as the released one, so d_k is below 1e-25 there (h19 at all three D, h15 and h17 at D 10000, h17 at D 20000) and
says nothing about the patch's error.

Criteria, written before the first run (the docstring of `patch_vs_shift.py` has them): check V, that p_k predicts d_k where a
step moved k ≥ 15 within [0.67, 1.5]; then g_k = |s_k| / e_k per D, with the verdict on its spread over D. V failed on the
first run (D 50000, h17: p / d = 6.525), so the absolute scale of p_k is not used and g_k's numbers are printed in
`patch_vs_shift.out` without a verdict. The scale-free R was written after that failure and before it was run:
R_k(D) = [|s_k(D)| / |s_k(50000)|] / [p_k(D) / p_k(50000)] at D 10000 and 20000, which is 1 for a shift that is the patch's error
with a gain independent of D. OK when both R lie in [1/3, 3], BAD when either is below 1/10 or above 10, WATCH between. The
shifts of h19 at D 10000 and 20000 sit at their D's floor (the largest |s| of h19, h21, h23 there, which carry random signs), so
those R are upper bounds. Controls: `--mutate` sets s_19 at the low D to its R = 1 value and R must read OK at h19; the planted
run feeds synthetic R = 1 shifts (all OK) and the same with s_19 at the low D cut by 1e-3 (h19 BAD, h15 and h17 OK).

Inputs not in this repository: the hp directory of the main repository's branch `wip/i1161-extrap-start` at `d50f2cfa`
(`harmonics_vs_D.py`, `moved_flags.py`, used for `H.load`, `H.coeffs`, `cubic`, `rel`), `I1161-mac/harmonics_vs_D_k23.csv` at
raw `920ffb535`, and the tail states of `I1098-mm5/ladder/D50000/tail` (`h13_M48_ph.npz`, `release_ls_h13`/`h15`/`h17`/`h19`
`_D50000.0000.npz`) with the sha256 in `tail50000.sha256`. h19's state was copied from mm5 by `hc exec` and matches the hash on
both sides; it is not in raw's main yet.

```
export PYTHON=<python with mpmath and numpy>
bash run_patch_vs_shift.sh <hp dir> <dir with the five .npz> <harmonics_vs_D_k23.csv> > patch_vs_shift.out     # exit 1 while V is BAD
bash run_patch_vs_shift.sh <hp dir> <dir with the five .npz> <harmonics_vs_D_k23.csv> --mutate > patch_vs_shift_mutate.out   # exit 0 when the control fires
python3 -I graph/plot_i1146_patch.py patch_vs_shift.csv <hp dir of choptuik-large-d> graph/i1146_patch_vs_shift.svg <data commit> > graph/plot_i1146_patch.out
```

The normal run exits 1 because V is BAD, by the criteria as written; no threshold was changed. `patch_vs_shift.out` and
`patch_vs_shift_mutate.out` were reproduced byte for byte by these commands.

| file | what it holds |
|---|---|
| `patch_vs_shift.py`, `run_patch_vs_shift.sh` | the test and its runner |
| `patch_vs_shift.out`, `patch_vs_shift.csv` | the cells (d_k, p_k, spread, |s_k|, at-floor flag), check V, R, the planted run |
| `patch_vs_shift_mutate.out`, `.csv` | the `--mutate` control |
| `tail50000.sha256` | hashes of the five tail states the test read |
| `graph/plot_i1146_patch.py`, `.out`, `i1146_patch_vs_shift.svg` | the shifts against D with the R = 1 line, and R at the two lower D |

The `drop_last` control of the stop rule is uninformative at D 50000 (t5, 2026-12-03): dropping a point there is no corruption.
`slow` and `planted` remain its controls there.

## 2026-12-03: D 50000's h21 released at outer 0

h21's outer 0 at D 50000 ended at 15:41:27 UTC. The three live files (`rls.log`, `nk.jsonl`, `release_ls.jsonl` of
`I1098-mm5/ladder/D50000/tail`) were read from mm5 read-only at 15:53 UTC and copied to `live_0303b/D50000_live_0303b/` (sha256 equal on
both sides, `READ_AT.txt`). No h21 band was registered (the registration of comment 7370528493 ended at h19), so nothing here is a hit or a
miss: `live_0303b/h21_outer0.py` reads each quantity against the stop rule's own bound and checks that its recomputed (a), (b) and (c) equal
`stop_rule.py`'s line for h21. The shift is `release_shifts.py`'s (taken + pending − carried); h19's untaken pending is the carried part of
h21's first `dDelta_full`.

```
# input tree: the raw clone at f35f32e5d plus the live files
bash live_0303b/build_root_0303b.sh <raw clone> f35f32e5d <new empty dir>/tree
# stop rule and its controls (copy live_0303b/run_0303b/{release_shifts.py,stop_rule.py,run_stop_rule.sh} to a fresh directory first)
bash run_stop_rule.sh <new empty dir>/tree                    # writes stop_rule_D*.log, control_*_D*.log, stop_rule_exits.txt beside it
python3 -I live_0303b/run_0303b/release_shifts.py <new empty dir>/tree live_0303b/far_shifts_D50000_0303b.csv 50000:48:I1098-mm5/ladder/D50000/tail
bash live_0303b/run_h21_outer0.sh live_0303b/run_0303b/stop_rule_D50000.log > live_0303b/h21_outer0.out                # exit 0
bash live_0303b/run_h21_outer0.sh live_0303b/run_0303b/stop_rule_D50000.log --mutate > live_0303b/h21_outer0_mutate.out   # exit 0 when it fires
python3 -I graph/plot_i1146_h21.py far_shifts.csv live_0303b/far_shifts_D50000_0303b.csv <hp dir of choptuik-large-d> graph/i1146_h21.svg <data commit> > graph/plot_i1146_h21.out
```

A clean rerun (fresh tree from `build_root_0303b.sh`, fresh copy of `run_0303b/`, `run_stop_rule.sh`) reproduced all 13 stop-rule files byte for
byte. `h21_outer0.out` and `h21_outer0_mutate.out` are `run_h21_outer0.sh`'s output.

| quantity | measured | bound | reading |
|---|---|---|---|
| outcome | released at outer 0, no step, `released_by` "harmonic step" (h19: "residual and dDelta") | | |
| \|`dDelta_full`\| | 4.1083e-26, of which h19's carried pending 4.1075e-26 | `--ddelta` 1e-25: 0.411 of it | released |
| \|s_21\| | 8.0678e-30 | 8.068e-05 of `--ddelta`; 1.964e-04 of the carried pending | |
| rule (a) | tail upper end 2.640e-31 | bar/10 2.10e-26 | pass |
| rule (b) | fall \|s_21\| / \|s_19\| 1.9641e-04 | ρ_pre 2.3390e-01 (limit 9.6075e-27) | pass |
| rule (c) | \|pending\| 4.1100e-26 + tail 2.640e-31 | `--ddelta` 1e-25: 0.411 of it | pass |
| verdict | stop after h21 (h23 droppable, about 1.7 h) | | |

The stop rule's verdict at D 50000 changed from `continue` (h19) to `stop after h21`; D 10000 and D 20000 stay at `stop after h17`
(their verdict lines are byte-equal to `live_0303/run_0303/`'s). Their logs differ from `live_0303/run_0303/`'s in two lines: the references
line (D 50000 now h13–h21, was h13–h19) and the tail line, because the D 50000 ratio there is now fitted with h21 (0.031699, was 0.23386).

Falls at D 50000, |s_k| / |s_previous harmonic|: h15 6.4894e-08, h17 6.6193e-02, h19 8.2626e-01, h21 1.9641e-04. The h21 shift (8.0678e-30) lies in
the range of the D 20000 shifts of h19, h21 and h23 (5.853e-30 to 1.029e-29: 0.784 to 1.38 times) and is 54.8 to 242 times the D 10000 range
(3.338e-32 to 1.474e-31). Those low-D values are at their D's floor, an upper bound. h19's 4.1075e-26 is 5.09e+03 times h21's own shift. Whether
8.0678e-30 is D 50000's floor is not established: h23 is the next value.

Time: 6162 s from 13:58:45 UTC; 10 products in 5884.87 s = 588.49 s per product, no preconditioner refresh, 277 s overhead. h19's products after its
refresh took 578.50 s each (h21's is +1.7%). The run's printed "predicted end 05:52 UTC" (57244 s) was 851 min after the end; the stage took 0.108 of
the printed duration. No h21 time was registered.

Controls: `h21_outer0.py --mutate` (dDelta_full and s_21 set to 3.0e-25, 3x `--ddelta`) must read "above", (b) FAIL and (c) FAIL; it did (exit 0).
The stop rule's `slow`, `planted` and `drop_last` fired at all three D (`stop_rule_exits.txt`). `drop_last` at D 50000 now fires (stages from h21
dropped: `stop after h21` → `continue`, tail spread 2.09e-31 → 1.25e-26); it stays uninformative at D 50000 by t5's ruling, and `slow` and `planted`
are that D's controls.

| file | what it holds |
|---|---|
| `live_0303b/D50000_live_0303b/` | the live `rls.log`, `nk.jsonl`, `release_ls.jsonl` read at 15:53 UTC, `READ_AT.txt` |
| `live_0303b/far_shifts_D50000_0303b.csv` | `release_shifts.py` on them |
| `live_0303b/build_root_0303b.sh`, `run_0303b/` | the input tree, the stop rule with its logs and controls |
| `live_0303b/h21_outer0.py`, `run_h21_outer0.sh`, `h21_outer0.out`, `h21_outer0_mutate.out` | the readings and the control |
| `graph/plot_i1146_h21.py`, `.out`, `i1146_h21.svg` | the shifts per harmonic at the three D |

## 2026-12-03: D 50000's h23 released at outer 0

h23's outer 0 at D 50000 ended at 18:20:01 UTC. The three live files (`rls.log`, `nk.jsonl`, `release_ls.jsonl` of
`I1098-mm5/ladder/D50000/tail`) were read from mm5 read-only at 18:23 UTC and copied to `live_0303c/D50000_live_0303c/` (sha256 equal on
both sides, `READ_AT.txt`). No h23 band was registered, so nothing here is a hit or a miss. `stop_rule.py` returns at h21 and prints no h23
line, so `live_0303c/h23_outer0.py` reproduces its h23 line with `line()` (the stop rule's own formulas; `line()` equals the printed h17, h19
and h21 lines as text) and checks `dDelta_full` and the shift against the CSV. The shift is `release_shifts.py`'s (taken + pending −
carried); h21's untaken pending is the carried part of h23's first `dDelta_full`.

```
# input tree: the raw clone at 31f22f4b8 plus the live files
bash live_0303c/build_root_0303c.sh <raw clone> 31f22f4b8 <new empty dir>/tree
# stop rule and its controls (copy live_0303c/run_0303c/{release_shifts.py,stop_rule.py,run_stop_rule.sh} to a fresh directory first)
bash run_stop_rule.sh <new empty dir>/tree                    # writes stop_rule_D*.log, control_*_D*.log, stop_rule_exits.txt beside it
python3 -I live_0303c/run_0303c/release_shifts.py <new empty dir>/tree live_0303c/far_shifts_D50000_0303c.csv 50000:48:I1098-mm5/ladder/D50000/tail
bash live_0303c/run_h23_outer0.sh live_0303c/run_0303c/stop_rule_D50000.log > live_0303c/h23_outer0.out                # exit 0
bash live_0303c/run_h23_outer0.sh live_0303c/run_0303c/stop_rule_D50000.log --mutate > live_0303c/h23_outer0_mutate.out   # exit 0 when both controls fire
python3 -I graph/plot_i1146_h23.py far_shifts.csv live_0303c/far_shifts_D50000_0303c.csv <hp dir of choptuik-large-d> graph/i1146_h23.svg <data commit> > graph/plot_i1146_h23.out
```

A clean rerun (fresh tree from `build_root_0303c.sh`, fresh copy of `run_0303c/`, `run_stop_rule.sh`) reproduced all 13 stop-rule files byte for
byte, the CSV and `h23_outer0.out`. `h23_outer0.out` and `h23_outer0_mutate.out` are `run_h23_outer0.sh`'s output.

| quantity | measured | bound | reading |
|---|---|---|---|
| outcome | released at outer 0, no step, `released_by` "harmonic step" (as h21) | | |
| \|`dDelta_full`\| | 4.1135e-26, of which h21's carried pending 4.1083e-26 | `--ddelta` 1e-25: 0.411 of it | released |
| \|s_23\| | 5.1487e-29 | 5.149e-04 of `--ddelta`; 2.452e-04 of the bar 2.1e-25; 1.253e-03 of the carried pending | |
| rule (a) | tail upper end 3.369e-30 | bar/10 2.10e-26: 1.604e-04 of it | pass |
| rule (b) | fall \|s_23\| / \|s_21\| 6.3818 | ρ_pre 5.9217e-02: 108 of it | FAIL |
| rule (c) | \|pending\| 4.1135e-26 + tail 3.369e-30 | `--ddelta` 1e-25: 0.411 of it | pass |
| verdict | stop after h21, unchanged (h23's 9514 s were not needed) | | |

h23's shift is 6.3818 times h21's. The tail estimate printed after h21 for everything past it was 2.641e-31 to 5.078e-31; the measured
|s_23| is 101.4 to 195 times that. Rules (a) and (c) hold with wide margin, and the first completed stage that passes all three is still h21.
Stopping after h21 leaves pending −4.1083e-26 where h23 leaves −4.1135e-26: the difference −5.148e-29 is 5.148e-04 of `--ddelta`.

Falls at D 50000, |s_k| / |s_previous harmonic|: h15 6.4894e-08, h17 6.6193e-02, h19 8.2626e-01, h21 1.9641e-04, h23 6.3818e+00. At D 20000 the
|s| of h19, h21 and h23 are 5.853e-30, 6.078e-30 and 1.029e-29 (span 1.76); at D 50000 h21 and h23 differ by 6.38. h23 at D 50000 is 5 to 8.8
times D 20000's h19–h23 range (5.853e-30 to 1.029e-29) and 349 to 1.54e+03 times D 10000's (3.338e-32 to 1.474e-31); h21's 8.0678e-30 lies in
D 20000's range (0.784 to 1.38 times). Those low-D values are at their D's floor, an upper bound. Whether 8.0678e-30 or 5.1487e-29 is D 50000's
floor is not established. Why h19 shifted 4.1075e-26 is not established.

Time: 9514 s from 15:41:27 UTC; 15 products in 9201.54 s = 613.44 s per product (h21's was 588.49 s, +4.2%), central difference, no
preconditioner refresh, 312 s overhead. The run's printed "predicted end 07:35 UTC" (57244 s) was 795 min after the end; the stage took 0.166 of
the printed duration. No h23 time was registered.

Controls: `h23_outer0.py --mutate` runs two. (1) |s_21| x 100 in `line()` must make its h21 line disagree with `stop_rule.py`'s printed h21
line (it did, so the equality check of `line()` can fail). (2) s_23 set to 1e-31 must give (b) pass and the reading "below h21". Both fired (exit 0). The stop rule's `slow`, `planted` and `drop_last`
fired at all three D (`stop_rule_exits.txt`). `drop_last` at D 50000 stays uninformative by t5's ruling, and `slow` and `planted` are that D's
controls. The D 10000 and D 20000 verdict lines are byte-equal to `live_0303b/run_0303b/`'s; their logs differ in the references line (D 50000
now h13–h23) and the tail line (the D 50000 ratio there is now fitted with h23: 6.1410e-02, was 3.1699e-02).

| file | what it holds |
|---|---|
| `live_0303c/D50000_live_0303c/` | the live `rls.log`, `nk.jsonl`, `release_ls.jsonl` read at 18:23 UTC, `READ_AT.txt` |
| `live_0303c/far_shifts_D50000_0303c.csv` | `release_shifts.py` on them |
| `live_0303c/build_root_0303c.sh`, `run_0303c/` | the input tree, the stop rule with its logs and controls |
| `live_0303c/h23_outer0.py`, `run_h23_outer0.sh`, `h23_outer0.out`, `h23_outer0_mutate.out` | the readings and the controls |
| `graph/plot_i1146_h23.py`, `.out`, `i1146_h23.svg` | the shifts per harmonic at the three D |
