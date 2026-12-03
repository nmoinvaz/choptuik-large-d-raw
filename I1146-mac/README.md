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
