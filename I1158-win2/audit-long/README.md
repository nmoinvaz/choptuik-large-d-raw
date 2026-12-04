# I1158-win2/audit-long: the 34 stored files under solver/proof that dh370's audit skipped as over 30 minutes, rerun at main

Machine win2 (Core Ultra 7 265K, 20 threads, 95 GB, Windows 11), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1158.

## Order (t5, #1158's comment of 2026-12-04 02:22 UTC, win2's row)

Run the 34 audit units skipped as over 30 min at main: below-normal priority, at most 6 at a time, started through WMI. Compare them by
the audit's own tools (`I1158-dh370/audit`: `classify.py`, `audit.tsv`), and add their rows. Raw `I1158-win2/audit-long`. Since #1159,
certificate outputs are bit-identical across platforms, so a difference is a finding, not the platform. Each item comes with a
control that is seen to fire, and a post on #1158. Do not edit README.md or the papers; propose text instead.

## Setup (fixed before the run)

| item | value |
|---|---|
| code under test | origin/main 983dd23b ("Math paper: the lower path's Krawczyk margins from the regenerated box") in `D:\choptuik-i1158w`; the stored files compared with are that checkout's. dh370's audit ran at `wip/i1158-audit` b28418ba; `git diff b28418ba 983dd23b -- solver/proof` is `gslow_svd.py` (new), `lemma6_jump_M.py` (+78 lines) and `lemmas_M_runs/fixed_point_guards.log`, none of them used by the commands below except `lemma6_jump_M.py` in the three 6a pilots |
| interpreter | `C:\Users\nathan\Source\venv-main1157` (Python 3.14.10, numpy 2.5.4, scipy 1.18.1, python-flint 0.9.0, requirements.txt of main) |
| runner | `tools/audit_run_win.py`, a port of `I1158-dh370/audit/audit_run.py` (blob b081f259; the original is kept as `tools/audit_run_dh370_orig.py`, `diff` shows the port's edits): same compare functions; the work copy is `git archive HEAD solver` at `D:\choptuik-i1158-audit-work`; each unit runs in a private tree (copy of `solver/proof` without the unit's declared outputs, junctions to the other `solver/` entries), `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONHASHSEED=0 PYTHONUTF8=1`, one process, cwd `solver/proof`. No symlinks (no privilege on this account), no `nice`/`timeout`: the cap kills the exact bash pid with `taskkill /T /F` (exit 124). Two mask additions for this machine's own Windows path prefix (`WROTE`, `PATHS`) |
| units | `tools/units_w.py`: 14 units that cover exactly the 34 files (checked against `audit.tsv`: the 68 skipped rows minus 19 `*_preP2b`, 13 inputs and pilots, `M5_PROGRESS.txt`, the killed run's log and two pilot logs); the commands are the inventory's and the documents' command forms |
| priority, parallelism | BelowNormal, `--jobs=6`, started by WMI `Win32_Process.Create` (outside the session) |
| memory | `commit_watch.ps1` once a minute to `commit.log` (alert only, `commit_alerts.txt` under 8 GB); the D 100000 tail (t5's) runs beside; if the headroom falls under 8 GB, my units are stopped by exact pid, never the tail |
| caps (s per unit) | M 5 boxes 8 h; mutated boxes with their readers 5 h; rows 12 h; the others 2 to 4 h |

## Controls, written down first

| what | control | seen to fire when |
|---|---|---|
| the port of the runner | six cheap units of dh370's audit rerun through it (`tools/validate_port.sh`, `validation/`): the status and size of each compared file equal dh370's `results/<id>.json` (4 equal, 2 differ with the same sizes) | any status or size differs from dh370's |
| the comparison, through the whole path | three planted units (`tools/units_ctl.py`: a flag changed, so the command is not the stored one): the comparison with the stored file must say `differs` | a planted unit says `equal` |
| the comparison, per output | `tools/control_compare.py`: for every compared file, an identity copy gives the run's status, and for each equal file one number changed in its last digit must make the comparison say `differs` | no mutation of an equal file fires |
| the 34 files | the mutated M = 5 boxes (w0, chart) carry D2's own controls: their `d2check` logs must say the midpoint form fails (exit 1) | the stored logs say it fails; a rerun that passes is a finding |

A deviation from a stored file is a finding to report with its size and place; nothing is loosened.

## Result

Main 983dd23b, win2 (Windows 11), BelowNormal, at most 6 units at a time, started through WMI. 14 units for the 34 files; no unit hit its
cap; every command exited as it should (below). First batch 2026-12-04 02:35 to 03:05 UTC; the two mutated-box units were rerun after a
slip (03:06 to 03:52).

| | dh370's audit.tsv | with the 34 rows (`merge_full/audit_new.tsv`, `classify.py`) |
|---|---|---|
| files | 530 | 530 |
| equal | 161 | 168 |
| differs, small | 13 | 13 |
| differs, big | 51 | 78 |
| not reproducible | 11 | 11 |
| skipped | 68 | 34 (by design: the 19 `*_preP2b` pre-fix records, inputs, pilots, a hand-kept note and a killed run's log; none is a command's output) |
| inventory, listed | 124, 102 | 124, 102 |

The 34 rows are `merge_full/audit_long_rows.tsv`; the whole table is `merge_full/audit_new.tsv`. Two other rows differ from dh370's on this
machine with this batch left out too (`merge_base/`, a baseline of `classify.py` alone): `lemmas_M_runs/fixed_point_guards.log` (main's stored
log was regenerated after the wip branch, a6cd2d60) and `b3_crosscheck_m1.log` (a second note: `fnmatch` is case-insensitive on Windows, so the pattern
`b3_crosscheck_M*.log` also matches `b3_crosscheck_m1.log`). Neither is part of this batch.

### Exit codes of the commands (`rcs.txt` of each unit, the same in all three runs)

All 0, except: `d2check` 1 and `d2mid` 1 in both mutated boxes (the control fires: the midpoint form fails, as the stored logs say);
`row11` 1 in the two hull units (RuntimeError "step size underflow" at disc 7 of row 11: the hull method fails there, kept for the
record); `pilot` 2 in `w_lemma6a_pilot_xi0.3` (G_slow not proved at the hier.py zero, as the stored log says).

### What the 34 files are

- 7 equal: `b3_outer_M3_K100.json` and `.log` (the JSON bit-identical in 10810 leaves, with `--prec=512`), `lemma6b1_runs/rows.log` (all 11 rows,
  171 lines), `trunc_hier_M5.log` and `trunc_hier_M5_cut.log`, `cover_M3_ray.log` and `cover_M3_ray_h1e-8.log`.
- 27 differ. None is a verdict change: every `verdict lines unchanged` of classify holds, and the hull's row 11 fails as before. The causes,
  each shown by a control below:
  1. **The stored run is shorter or resumed (P, R; 8 files).** Hull row 11 (3 logs): the stored run stopped after disc 6; its 7 lines
     are equal to the printed digits, main goes on to disc 7 (fails) and the traceback. M = 5 boxes (3 logs): the stored run stops at arc step
     650 (3e-11) or 800 (the 1e-12 runs) of 863; on its 110 or 116 progress lines `t`, `h` and the state radius are equal (one line each of two logs differs, 0.16 % and 0.77 %). The
     certified cover (2 logs): the stored ray log is a resumed run, "resumed at row 6, set radius 7.49e-09", and its row 11 starts from that
     ray.json; the uninterrupted rerun equals dh370's step 5 F3 run on Fedora (below).
  2. **The linear-algebra switch of #1159 (L; 21 files, 3 of them also P).** Main with `DETLA_LA=numpy` gives the same output as the code before the switch
     (4d24b2c6) for the 6 pilot files, the 4 hull `ray*.json` and the 5 box logs' progress lines (all 122 lines, all quantities); main
     with the default (flint) differs from both. Sizes: the hull `ray*.json` differ in 242 more leaves of 414 (start sets and leg radii,
     max rel 0.045 to 0.052); the boxes' derivative radius differs on about 40 of 116 lines, up to 13 % (numpy 1.8 %); the mutated boxes'
     `V0` and `W` radii up to 10 % and 12 %, `V(X)` radius equal on all 122 lines; pilots: `rho6a` [0.03043539712 +/- 3.1e-12] stored,
     [0.03043281120 +/- 5.9e-13] flint, [0.03039643579 +/- 2.9e-12] numpy mode. The verdicts are the same.
  3. **A key added since the stored file (K; 1 file).** `trunc_hier_M5_K13_J500_w1.0000.json` has the new key `dps`; the other 41 leaves are
     equal. The pilot JSONs `xi0.2` and `xi0.3_phat` also carry the new keys `lohner_order` and `x_box`.
  4. The classifier's line-by-line comparison overstates the box logs: main prints three new report lines (`ray: N steps rejected`,
     `arc: ...`, `real: ...`) that the stored logs and 4d24b2c6 do not have, so every later line is shifted: 55 of 118 lines, max rel 0.66,
     are the classifier's numbers, and the matched numbers are in `checks/box_align.txt`.
- **A residual that this batch cannot assign:** at 4d24b2c6 (numpy, this platform) the pilots, the hull `ray*.json` and the boxes also differ from
  the stored files (pilot `rho6a` 0.03039643579 against 0.03043539712, `H_max` 10.7186 against 10.7225; hull ray.json 26 leaves, rel 0.035). The
  stored files were made by older code, on another platform, with the platform-dependent numpy path; which of the two moved them is not
  settled here, and settling it needs the stored file's own commit. Flint mode, the platform-independent path, is checked against dh370's
  F3 run (below).

### The cross-platform check of #1159 (the one unit with a second platform)

dh370's step 5 F3 run (`I1159-dh370/step5-F3`, Fedora, wip/1159-detla 2ab9d5f4, venv-i800) has the certified M = 3 cover: `cover_M3_ray.log`,
`cover_M3_row11.log`, `lemma6b1_runs_M3_cert/ray.json` and `row_11.json`. This batch's unit `w_cover_M3_cert` (Windows, main 983dd23b):

| file | Fedora F3 against win2 |
|---|---|
| ray log (12 lines), row 11 log (12 lines) | equal after the command line and the run times |
| `ray.json` (2.26 MB), `row_11.json` | every leaf equal except the 12 and 13 `sec` run times (`row_11.json` differs in bytes by its newlines: CRLF on Windows) |

main's `lemma6b1_cover_M.py` differs from 2ab9d5f4 by 69 lines (guards, the Lohner-order report, the `c1check` tolerances); the output is equal anyway. Control: one ulp of
`Q[0, 0]` in the 50th `qr` call (`DETLA_LA_PERTURB_QR=50`) changes 7051 leaves of `ray.json` (radii at 1e-88) while the 3-digit log stays
equal: the JSON identity is the strong one and the log identity alone would not show a one-ulp difference. The same control at N = 1 changed
nothing (the first `qr` call does not reach the output): kept in `perturb_ctl_N1_no_effect/`.

### Controls (seen to fire)

| control | result |
|---|---|
| the port of the runner on dh370's units | 6 units: status and sizes equal dh370's `results/` (`validation/`, `validate_port.out`) |
| three planted units through the whole path | all three say `differs` (`validation/results/ctl_*.json`) |
| `tools/control_compare.py` (`checks/control_compare.out`), per file: identity, and one number changed in an equal file | identity same on all 34; every equal file's mutation fires except `b3_outer_M3_K100.log`, which has no result digit (order, run time); its structural controls fire (`checks/b3_log_structural_control.out`: order 55 -> 56, one line dropped, the JSON name changed: all `differs`) |
| the mutated M = 5 boxes (D2's own controls) | `d2check` exit 1 in both, "its midpoint is within 3 err + 1e-10 of the finite differences: False", as the stored log (worst ratio 0.159 against 0.152) |
| la switch | `DETLA_LA=numpy` at main reproduces 4d24b2c6 on every pilot, hull JSON and box progress line, so the differences between main and 4d24b2c6 are the switch |
| the old-code control | 4d24b2c6, same 14 units (`old_4d24b2c6/`) |
| `check_numbers.py --selftest` (main 983dd23b) | 2396 of 2396 checks pass; 2396 of 2396 reject a value shifted by one unit; 2 of 2 input mutations rejected |
| `check_links.py`, `--selftest` | 1289 links, 0 broken; selftest 28 anchors, 15 planted links (9 must fail) pass |

`tools/three_way.py` compares the three runs file by file (`checks/three_way.tsv`).

### Findings table (status against the stored file, by `classify.py`'s compare)

| file | main, flint | 4d24b2c6 | main, `--la=numpy` | cause |
|---|---|---|---|---|
| `logs/A_M_box_M5_1e-12a.log` | differs 55/118 rel 0.66 13 struct | differs 51/118 rel 0.018 8 struct | differs 56/118 rel 0.64 13 struct | P+L: stored run stops at arc step 800 (new: arc to its end, then the real leg); three new report lines `leg: N steps rejected` shift the line-by-line comparison of every run at main, so its 0.5 to 1 is not the numeric size, the matched lines below are; t, h, state radius equal on 116 of 116 lines; derivative radius equal on 73, max 13% (numpy mode 1.8%) |
| `logs/A_M_box_M5_1e-12b.log` | differs 55/118 rel 0.66 13 struct | differs 51/118 rel 0.018 8 struct | differs 56/118 rel 0.64 13 struct | P+L: as 1e-12a; state radius 115 of 116 equal (one line 0.16%, flint only) |
| `logs/A_M_box_M5_3e-11.log` | differs 54/112 rel 0.51 19 struct | differs 53/112 rel 0.049 14 struct | differs 57/112 rel 0.51 19 struct | P+L: stored run stops at arc step 650 (new: arc to its end, then the real leg); three new report lines `leg: N steps rejected` shift the line-by-line comparison of every run at main, so its 0.5 to 1 is not the numeric size, the matched lines below are; 110 lines; state radius 109 equal (one line 0.77%, numpy mode 0.37%); derivative radius equal on 74, max 9.6% (numpy 71, 4.9%) |
| `logs/A_M2_box_M5_1e-10_mut_w0.log` | differs 62/126 rel 1 10 struct | differs 55/126 rel 0.094 1 struct | differs 60/126 rel 1 10 struct | L: stored run complete (122 progress lines; the three new `steps rejected` lines shift the line comparison); V(X) radius equal on 122 of 122; V0 radius equal on 89, max 10%; W radius on 70, max 12% (numpy: 100, 9.4%; 72, 5.8%) |
| `logs/A_M2_d2check_M5_1e-10_mut_w0.log` | differs 7/7 rel 0.83 | differs 7/7 rel 0.17 | differs 7/7 rel 0.83 | L: midpoint form fails (exit 1), as the stored log says; ratio 0.152 stored, 0.159 new |
| `logs/A_M2_d2mid_M5_1e-10_mut_w0.log` | differs 19/20 rel 0.85 | differs 19/20 rel 0.4 | differs 19/20 rel 0.85 | L: enclosure digits; verdict lines unchanged |
| `logs/A_M2_krawczyk_M5_1e-10_mut_w0.log` | differs 16/23 rel 0.32 1 struct | differs 15/23 rel 0.29 1 struct | differs 15/23 rel 0.29 1 struct | L: interval endpoints in the 13th digit (radius 5.58e-13 against 5.44e-13); verdict unchanged |
| `logs/A_M2_box_M5_1e-10_mut_chart.log` | differs 63/126 rel 1 10 struct | differs 59/126 rel 0.19 1 struct | differs 62/126 rel 1 10 struct | L: as w0; V0 89, max 10%; W 67, max 9.8% (numpy: V(X) 121 of 122, V0 100, W 67 max 19%) |
| `logs/A_M2_d2check_M5_1e-10_mut_chart.log` | differs 7/7 rel 0.34 | differs 7/7 rel 0.3 | differs 7/7 rel 0.34 | L: midpoint form fails (exit 1), as stored |
| `logs/A_M2_d2mid_M5_1e-10_mut_chart.log` | differs 19/20 rel 0.85 | differs 18/20 rel 0.55 | differs 19/20 rel 0.85 | L: as w0 |
| `logs/A_M2_krawczyk_M5_1e-10_mut_chart.log` | differs 17/23 rel 0.32 1 struct | differs 16/23 rel 0.29 1 struct | differs 16/23 rel 0.29 1 struct | L: as w0 |
| `b3_outer_M3_K100.log` | equal | equal | equal | E: no result digit in it (order, run time), structural controls fire |
| `b3_outer_M3_K100.json` | equal | equal | equal | E: bit-identical at --prec=512 in all three runs |
| `trunc_hier_M5.log` | equal | equal | equal | E |
| `trunc_hier_M5_K13_J500_w1.0000.json` | differs 1/42 rel 0 1 struct | differs 1/42 rel 0 1 struct | differs 1/42 rel 0 1 struct | K: one new key, `dps`; the other 41 leaves are equal |
| `trunc_hier_M5_cut.log` | equal | equal | equal | E: every stored line is in the new log |
| `lemma6b1_runs/rows.log` | equal | equal | equal | E: 11 rows, 171 lines |
| `lemmas_M_runs/cover_M3_cert_ray.log` | differs 6/13 rel 0.71 2 struct | differs 6/13 rel 0.71 2 struct | differs 6/13 rel 0.71 2 struct | R: stored is a resumed run (row 6, set radius 7.49e-09 reloaded, radii +1%); the new log equals dh370's F3 log line for line |
| `lemmas_M_runs/cover_M3_cert_row11.log` | differs 6/12 rel 0.036 | differs 6/12 rel 0.036 | differs 6/12 rel 0.036 | R: row 11 starts from the stored ray.json (resumed); radii 5.1e-07 against 5.0e-07; equals F3's row 11 line for line |
| `lemmas_M_runs/lemma6a_pilot_M3_xi0.2.log` | differs 22/25 rel 0 22 struct | differs 22/25 rel 0 22 struct | differs 22/25 rel 0 22 struct | L: lines of the pilot's printout; verdict lines unchanged; numpy mode = 4d24b2c6 |
| `lemmas_M_runs/lemma6a_pilot_M3_xi0.2.json` | differs 8/18 rel 0.81 5 struct | differs 8/18 rel 0.049 5 struct | differs 8/18 rel 0.049 5 struct | L+K: new keys lohner_order, x_box; enclosure radii and rho6a move; numpy mode = 4d24b2c6 |
| `lemmas_M_runs/lemma6a_pilot_M3_B.json` | differs 724/733 rel 0.39 | differs 728/733 rel 1 | differs 728/733 rel 1 | L: B matrix: 724 of 733 leaves differ in flint mode, 728 in numpy mode; numpy mode = 4d24b2c6 |
| `lemmas_M_runs/lemma6a_pilot_M3_xi0.3.log` | differs 25/27 rel 0.0013 24 struct | differs 25/27 rel 0.0013 24 struct | differs 25/27 rel 0.0013 24 struct | L: lines of the pilot's printout; verdict lines unchanged; numpy mode = 4d24b2c6 |
| `lemmas_M_runs/lemma6a_pilot_M3_xi0.3_phat.log` | differs 3/6 rel 0.24 | differs 3/6 rel 0.24 | differs 3/6 rel 0.24 | L: lines of the pilot's printout; verdict lines unchanged; numpy mode = 4d24b2c6 |
| `lemmas_M_runs/lemma6a_pilot_M3_xi0.3_phat.json` | differs 12/22 rel 0.17 9 struct | differs 12/22 rel 0.075 9 struct | differs 12/22 rel 0.075 9 struct | L+K: new keys lohner_order, x_box; enclosure radii and rho6a move; numpy mode = 4d24b2c6 |
| `lemmas_M_runs/cover_M3_ray.log` | equal | equal | equal | E |
| `lemma6b1_runs_M3/ray.json` | differs 246/414 rel 0.05 5 struct | differs 26/414 rel 0.035 5 struct | differs 26/414 rel 0.035 5 struct | L: flint 242 more leaves than numpy mode (start sets, radii of the legs 1e-7); numpy mode = 4d24b2c6 |
| `lemma6b1_runs_M3/ray_partial.json` | differs 246/414 rel 0.05 5 struct | differs 26/414 rel 0.035 5 struct | differs 26/414 rel 0.035 5 struct | L: as ray.json |
| `lemmas_M_runs/cover_M3_row11_h1e-9_hullrestart.log` | differs 14/7 rel 0 14 struct | differs 14/7 rel 0 14 struct | differs 14/7 rel 0 14 struct | P: same run as cover_M3_row11.log |
| `lemmas_M_runs/cover_M3_row11.log` | differs 14/7 rel 0 14 struct | differs 14/7 rel 0 14 struct | differs 14/7 rel 0 14 struct | P: stored stops after disc 6 (1090 s); its 7 lines are equal to the printed digits; new: disc 7 fails, then RuntimeError (step size underflow), exit 1 |
| `lemmas_M_runs/cover_M3_ray_h1e-8.log` | equal | equal | equal | E |
| `lemmas_M_runs/cover_M3_row11_h1e-8_hullrestart.log` | differs 14/5 rel 0 14 struct | differs 14/5 rel 0 14 struct | differs 14/5 rel 0 14 struct | P: as cover_M3_row11.log, at h = 1e-8 |
| `lemma6b1_runs_M3/ray_h1e-8.json` | differs 247/414 rel 0.056 5 struct | differs 23/414 rel 0.028 5 struct | differs 23/414 rel 0.028 5 struct | L: as ray.json |
| `lemma6b1_runs_M3/ray_partial_h1e-8.json` | differs 247/414 rel 0.056 5 struct | differs 23/414 rel 0.028 5 struct | differs 23/414 rel 0.028 5 struct | L: as ray.json |

## Regeneration (t5's next order, 4 Dec 2026)

The 14 units were rerun at origin/main 24430df0 and 21 of the 27 differing files committed on `wip/i1158-long` (the six pilot files are not:
they are platform-dependent): `../long-regen/README.md`. Correction to the first post: the stored `A_M_box_M5_3e-11.log` stops at arc step
650, not 800 (the two 1e-12 logs at 800).

## Slips, kept in the folder (nothing was loosened to pass)

| what | effect | kept as |
|---|---|---|
| `--timeout` default of the runner is 1800 s and it caps every unit's own limit (`min(timeout, limit)`) | the two mutated boxes were killed at 1800 s (exit 124) in the first batch; rerun with `--timeout=86400` at main (03:06 to 03:52), a unit's own cap is now what applies | `results_old/superseded/*timeout_1800_default_cap*` |
| `b3_outer_M.py 3 100` without `--prec=512` (its default is 400) | 3598 of 10810 leaves differ; with `--prec=512`, the stored JSON's precision, bit-identical | `results_old/superseded/*prec400_default*` |
| the first launch of the old-code control used the default timeout | killed by exact pid, relaunched | `results_old/superseded/old_control__killed_at_start_timeout_cap.out` |
| the first `control_compare.py` run had no `AUDIT_CHECKOUT` | the import of `step5_compare` failed; rerun with `tools/run_control_compare.sh` | `checks/control_compare__first_try_no_env.out`, `checks/exit_codes__first_try.txt` |
| `DETLA_LA_PERTURB_QR=1` | changes nothing in the output of the certified ray (the first `qr` call does not reach it); N = 50 fires | `perturb_ctl_N1_no_effect/`, `perturb_N1.out` |
| `merge_classify.sh` had an `rm -rf` of its work area | replaced by `mv` to a dated name before the last run | `tools/merge_classify.sh` |

## Time

The units ran 2 to 23 min, the two mutated chains 36 to 46 min, beside the D 100000 tail (commit headroom 74.8 GB at the lowest, no alert).
The stored times are much longer than these: the pilot `xi0.2` JSON says `sec` 3014 s (here 170 to 190 s); the stored certified cover ray log
adds up to 1621 s over its legs (here 150 s; F3 on Fedora 283 s by its JSON). Only the two mutated chains took more than 30 min here.

## Proposed text (nothing edited)

`proposed_classify_notes.txt`: entries for `NOTES` of `classify.py`, the command of `b3_outer_M3_K100` (`--prec=512`), and the
case-sensitivity fix of its two `fnmatch` calls. README.md and the papers are not touched; no number of them depends on these files.

## Layout

```
audit-long/
  README.md  findings_table.md  proposed_classify_notes.txt
  results/ new/                   the first batch at main (flint), with rcs.txt of each unit (new/<id>/keep__rcs.txt)
  old_4d24b2c6/{results,new}      the same units at 4d24b2c6 (D:\choptuik-i1158o), work copy D:\choptuik-i1158-audit-work-old
  la_numpy_main/{results,new}     main with DETLA_LA=numpy
  perturb_ctl/ perturb_ctl_N1_no_effect/   the one-ulp control of the F3 comparison
  merge_base/ merge_full/         classify.py alone / with the 34 rows (audit_new.tsv, audit_long_rows.tsv, audit_changed_rows.txt)
  checks/                         control_compare, check_numbers/check_links outputs, three_way.tsv, box_align.txt, b3 structural control
  validation/                     the port check and the planted controls
  results_old/superseded/         the slips above
  tools/                          runner port (audit_run_win.py), units_w.py, control_compare.py, three_way.py, box_align.py, run_*.sh
```
