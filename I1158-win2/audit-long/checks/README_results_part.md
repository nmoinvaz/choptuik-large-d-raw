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
     800 of 863; on its 116 progress lines `t`, `h` and the state radius are equal (one line each of two logs differs, 0.16 % and 0.77 %). The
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

