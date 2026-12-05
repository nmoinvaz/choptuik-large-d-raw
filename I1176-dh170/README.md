# I1176-dh170: pilot of the quad-double polish of double-double Delta rows (D 10, 40, 70) and the sweep plan

Machine: dh170 (Fedora 45, i7-7700, 4 cores, 8 threads, 31 GB), Linux x86-64.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1176
Code: `hp/qd_window.py` on branch wip/i1176-pilot (`--kfreeze`, `--plant`), kernel of `~/Source/choptuik-1169-bump-venv`
(hp 154aa4ea, multidouble 6.8.0). Every run: 2 threads, `nice -n 10`, 3 to 4 jobs at a time (load 5 to 6).

Files

- `BAR.md`: the rows, the bars and the planted control, written 20:46 UTC before the first run.
- `inputs/`: the stored states used (copies; sha256 of the three bar rows in BAR.md).
- `run1176.sh TAG STATE KFREEZE [PLANT]`: the call (`MODE=pinned` for the pinned system); `run_<TAG>.log` is its log,
  `rec_<TAG>.jsonl` its record, `states/` the polished states of the unplanted converged runs.
- `rec_D10`, `rec_D40`, `rec_D70`: the three unplanted polishes of the bar rows. `rec_D10p`, `rec_D40p`, `rec_D70p`: the
  same with the planted Delta (+10 x err). `pilot.jsonl` is those six, the input of `check_bar.py`.
- `check_bar.py PILOT.jsonl DELTA_ALL.csv`: applies the bars, exits 1 when one fails; `--selftest` is its two controls.
- `pilot_table.py` / `pilot_table.txt`: every record against its stored row (steps, seconds, |F|, polished Delta,
  difference in units of err).
- `sweep_plan.py` / `sweep_plan.txt`: the plan's counts, seconds per row and state folders, read from a git revision of
  the raw-data repository (origin/main 8c1149fce at 21:08 UTC). `sweep_basin.py` / `sweep_basin.txt`: the pinned rows'
  expected cost from #940's convergence rate by D.

Probes, not bar rows (no bar applies; none is in `pilot.jsonl`)

- `rec_P7`: a pin-7 state (T73/t73/pin7_D69.7686.npz, row D 69.768626) polished once; full mode stalled at |F| 5.9e-17.
- `rec_D70pm`: the D 70 state in `--mode pinned`; converged in 70 s, 1.44 err from the stored Delta (another quantity).
- `rec_D60`: up14_D60.3063.npz (row D 60.306291, check), the class of 107 dd rows at D 59.8 to 61.
- `rec_D70q2`, `q01`, `q001`, `q0001`: the D 70 plant at 2, 0.1, 0.01 and 0.001 x err on the stored start; none converged.
- `rec_D70v`: B3 (BAR.md addendum), the start P + c (S - P) with c = 4.49 (`inputs/pin5_D70.1146_valley.npz`, built by
  `valley.py build`); its record has plant 0 because the plant is in the input file. Stalled at its first step.
- `rec_D70P8.1e-18`, `P8.1e-20`, `P8.1e-22`, `P8.1e-24` (B4): the plant added to P, the polished state
  (`inputs/pin5_D70.1146_P.npz`, a copy of `states/pin5_D70.1146_full.npz`). 8.1e-20 and smaller converge back to P
  (polish - P 9e-29 or less); 8.1e-18 does not.
- `valley.py`: `build`, `check` and `--selftest` of B3 (needs the kernel venv for hpkernel.driver; `python -I`).

`superseded_rounded_plant/`: the first planted runs, whose plant was added to the leading f64 of Delta only and was
rounded (0.89x of the request at D 10, lost at D 70). `--plant` now adds the plant as an exact sum over the four parts;
the old records are kept as the control that the new check can tell the two apart.

Second part (22:00 to 23:00 UTC 4 Dec: B5, B5b, B6, B6b, B7, B7b, B7c, B7d of BAR.md; each bar was written before its runs)

- `diag1176.py`: B5 (`main`, `k5b`), B5b (`subspace`, block inverse iteration), `sing STATE KF OUT` (weakest singular values of J at a
  stored state of the system at kfreeze KF, -1 = no cut), `--selftest`. `diag_B5.json`, `diag_B5_k5b.json`, `diag_B5b.json`,
  `diag_sing_*.json` (8 weakest values), `diag_sing32_*.json` (all 32 of the block), and `run_diag_*.log`, `run_sing*.log`.
- `run_kf.sh TAG STATE KFREEZE [PLANT]`: one full-mode polish at a freezing cut; `rec_kf<K>_D<n>.jsonl` its record (K n = no cut;
  suffix P = kf 13 from P, p = planted, S = from the stored state, c = chained from the kf 21 polish), `states_kf/<TAG>/` its
  polished state, `run_kf*.log` its log. `queue_kf.txt`, `queue2.txt`, `queue3.txt`, `q4.txt` are the command lists and `sched.sh` runs
  one list's lines when fewer than 4 of my python jobs run. The three logs `run_kf19_D70.log`, `run_kf21_D70.log`,
  `run_kf23_D70.log` end in "-threads: command not found, exit 127": `run_kf.sh` was edited while they ran. Their records and states are
  complete; do not read their exit lines.
- `kf_table.py [DIR]`, `--selftest`: the cut table by D with R1 to R4, the 1e-23 reading and the labeled chained rows; exits 1 when
  a control or a B0 of kf 13 to 21 fails.
- `inputs/pin5_D68.0000.npz` (the stored state of row D 68, T73/t73 at raw 8c1149fce), `pin5_D68.0000_P.npz` (its kf 13 polish),
  `pin5_D70.1146_P.npz`, `pin5_D70.1146_K21.npz` (the kf 21 polish of P), `pin5_D70.1146_Pn.npz` (the chained no-cut polish),
  `pin5_D68.0000_K21.npz`.
- `err_vs_cut.py DELTA_ALL.csv`, `--selftest`, `err_vs_cut.txt`: the kf 13 cut c(D) at D 68 and 70 against the stored err of the 56 qd rows
  and the 834 pinned T73/T75 rows of `hp/data/delta_all.csv` (branch wip/i1176-pilot 8ca00723, sha256 856809e3e3ba3e97...).
  `kf_table.txt` is the output of `kf_table.py`.
- `diag_sing32_kf13_P.json` (control), `diag_sing32_kf21_K21.json`, `diag_sing32_kfn_K21.json`: the resolved values of the block (an entry of
  1e150 is an unresolved direction of the block's strong end, to be ignored).

Third part (22:20 to 23:30 UTC 4 Dec: B8, B8b, B8c of BAR.md; the cut at D 73 and the plant ladders)

- D 73.0 (state `inputs/pin5_D73.0000.npz`, I940-dh610/runs/states/pin5_D73.0000_full.npz): `rec_kf13_D73`, `rec_kf13P_D73` (R3), `rec_kf15_D73`, `rec_kf17_D73`
  converged; `rec_kf21_D73` (kf 21 from P73) did not (B0 fails, |F| halves per step), so the kf 21 value is `rec_kf21_D73c` (from the kf 17 polish
  `inputs/pin5_D73.0000_K17.npz`) and the no-cut value `rec_kfn_D73c` (from `inputs/pin5_D73.0000_K21.npz`), both labeled chained. `chain_D73.sh` is
  that chain. `hp/freezing_cut.py` of the pull request reads these.
- Plant ladders (B8): `b8_ladder.txt`, `b8_ladder2.txt`, `b8_ladder3.txt` are the command lists, `sched_bg.sh LIST` runs one list's lines when fewer
  than 4 of my python jobs run (`sched_*.log`). Records `rec_kf21q22_*` and `rec_kf21q24_*` (kf 21 with a plant of 8.1e-22 and 8.1e-24), `rec_kfnq*`
  (no cut), at D 68, 70 and 73. `rec_kf21q_*` is the 8.1e-20 plant. `inputs/pin5_D73.0000_Pn.npz` is the no-cut polish of D 73.
- `kf_table.py` reads the chained rows and the plants; its output is `kf_table.txt`. `err_vs_cut.py` is the 22:26 UTC report's script and is kept as it ran.
- `sweep_kf21.py SWEEP_BASIN.TXT`, `sweep_kf21.txt`: the kf 21 polish's cost of the 754 pinned rows, from `sweep_basin.txt` and the measured staged cost (BAR.md B6; kf 17 stage at D 73); no new run.
- Fourth part (23:00 UTC 4 Dec): BAR.md B8d, the plant ladders at D 68, 70.1146 and 73 (`rec_kf21q*`, `rec_kfnq*`, `b8_ladder4.txt`); `kf_table.txt` regenerated.
- Fifth part (00:03 UTC 5 Dec), t5's go on the in-range rows: BAR.md B9 outcome and B10 outcome. `route_check.py` / `route_check.txt` (B9 item 1, the route
  check at D 68, 70.1146 and 73). `rows_list.py` builds `rows_stored.csv` (the stored rows), `rows_in.txt` (22 rows of D 68.0 to 70.114552 that
  were not pilots), `rows_out.txt`, `rows_pilot.txt`, `rows_sha256.txt`. `row_chain.sh D<D> FILE` runs the three stages of one row (kf 13 from the stored
  state, kf 17 from that polish, kf 21 from that) and stops on a B0 failure; `sched_bg.sh LIST` runs a list; `run_rows_in.log`, `sched_stall.log` are the
  logs. Records `rec_rwD<D>_k13|k17|k21.jsonl`, states `states_kf/rwD<D>_k<K>/`, inputs `inputs/rows/` (56 stored states). `rows_stall.txt` is the list of
  the two one-step rows D 72.4 and D 73.1 (D 72.0 ran in the pilot list). `row_check.py HPDIR [DIR] [--csv OUT] [--mutate=shift|strparts]` applies B0, B1, B1c
  (`--selftest` has its controls); `row_check_all.txt` / `row_check_all.csv` are its output on all 27 rows, `row_check_pilots.txt` the pilots'. `onestep_survey.py
  DELTA_ALL.csv DELTA_QD.csv RAWTREE` lists the qd-valued rows whose stored Delta is a one-step value (`onestep_survey.txt`; `--selftest`). `hp/kf21_rows.py` of the
  pull request reads the `rec_rw*`, `rec_kf21_D70`, `rec_rt21*` records and the states under `states_kf/`.
- Sixth part (04:15 to 05:20 UTC 5 Dec), t5's gate (2), BAR.md B11 addendum and B11 outcome: the pilots (D 71.5, 72.8, 73.0), the 72.0 and 73.1 probes
  (`row_probe.sh`, `rec_rwD72.0_k17|k21`, `rec_rwD73.1_k13|k17`; D 73.1 fails B0), the 26-row sweep (`rows_rest_b11.txt`, `sweep_b11.txt`, `sched_b11_sweep.log`,
  `rec_rwD<D>_k13|k17|k21.jsonl`), the plants of 8.1e-24 at D 71.5 and 72.4 (`rec_kf21q24_D71.5`, `_D72.4`; neither converges), route check 2 at D 71.5
  (`rec_rt15_D71.5`, `rec_rt17b_D71.5`, `rec_rt21b_D71.5`; `route_check.py --Ds 68,70,71.5,73` is `route_check_b11.txt`, its control `route_check_b11_mut.txt`).
  `row_check_all.txt` / `row_check_all.csv` are `row_check.py` on all 56 rows (55 take the kf 21 value; `--c13 c13_points.csv` writes the measured c13).
  `c13_fit.py c13_points.csv freezing_cut.csv` (`c13_fit.txt`; `--selftest`) is item (e): F1 fails at 1.53e-5 c13, so the cut table keeps its three nodes.
  `hp/kf21_rows.py` of the pull request reads these records.
- Seventh part (05:25 to 05:50 UTC 5 Dec), t5's two questions before the push (hc, after the 05:25 UTC report):
  - `update_delta_controls/`: `main_skips.sh` runs the six update_delta controls (chain, projector, qd_neighbours, one_sided, cut_qd, cut_pinned) on a
    detached worktree of main 95673449 with the pinned raw tree (`main_skips.out`, `main_skip_<control>.log`): chain, projector, qd_neighbours and
    one_sided exit 2 on main too (no rows of the kind), cut_qd and cut_pinned exit 1 (fire). `cut_back.log` is the replacement for cut_qd on this branch
    (`export_delta_all.py --verify --mutate=cut_back`: the cut added back to the kfreeze 21 rows' Delta; exit 1, "verify: 2537 of 2539 rows equal their sources").
    `update_delta_branch.log` and `update_delta_final.log` are `update_delta.py` on the branch (the second after the cut_back change: exit 0, 0 rows changed
    on the rerun, the four controls above skipped, cut_back and cut_pinned fire).
  - `series_attribution/`: `series_decomp.py` (VARIANTS=old,new,newval_oldsig,oldval_newsig; `series_decomp.log`, and old_plus2,new_noN in
    `series_decomp2.log`) feeds `track_c.load_real` the rows of main's `delta_all.csv` (`delta_all_head.csv`) and of the branch with the values or the
    err of the changed rows swapped. `track_c_real.log` and `track_c_real_old.log` are `track_c.py real` on the branch and on main.
  - `PROPOSED_README.md` and `proposed_quotes.patch`: the old and new lines of the series quotes (t5 edits the README).
- Eighth part (05:58 UTC 5 Dec, t5's desk task after the merge, main e413fbed): `remaining/` holds main's `delta_all.csv` and `delta_err_terms.csv`, `census.py` and `census.txt` (the rows left, the pinned rows' gain per D bin), and `dd_floor.py` with `dd_floor.log` (track C with the dd rows' err at main, x10 and at the 1e-16 floor; run with the venv python, hp of branch wip/i1176-kf21b, 32 s per variant). Nothing was run on the solver.
