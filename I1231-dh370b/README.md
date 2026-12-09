# I1231-dh370b: second dh370 lift unit of #1231, D 3.06875 to M 512 and D 3.11875 to M 384

Machine: dh370 (Fedora, i7-8700, 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231

Ordered by t5 on 2026-12-08 (answers to the proposal, comment 7531854061). The first unit `i1231-lift` (folder `I1231-dh370`)
still runs D 3.075 M 512 from its own copy of `lowd_lift.sh`, which is left alone. This unit, `i1231-lift2`, runs the
fixed script (`tools/lowd_lift.sh`, byte for byte the one in `I1231-dh370/tools` at raw 22b96a7f3: the state name comes from
`lowD_dd.dname(D)`, six decimals for D 3.06875) from this folder, with its own list and claim folder.

    systemd-run --user --unit=i1231-lift2 --setenv=PY=$HOME/Source/venv-1169/bin/python \
      --setenv=HP=$HOME/Source/choptuik-1169md/hp --setenv=THREADS=5 \
      bash <raw clone>/I1231-dh370b/tools/i1231_lift2.sh <raw clone> I1231-dh370b

- `tools/i1231_lift2.sh`: starts `lowd_lift.sh` with one lane now (lane A). Lane B starts when `systemctl --user is-active
  i1231-lift` prints `inactive` (or `failed`), so at most two lifts at 5 threads run. A lane takes the next unclaimed
  point of `inputs/list.txt`, so each point runs once, whichever lane reaches it. Tested with a stub script and a stub unit
  (B starts after the unit ends; a mutant without the wait starts B while it is active).
- `inputs/list.txt`: D 3.06875 from its M 320 input, ladder 384,512; D 3.11875 from macm3's converged M 320 state
  (`I1231-macm3/states/lift1231_D3.118750_M320.npz`, raw 0c2008a4f, same blob as in `inputs/`), ladder 384.
- D 3.06875 M 384 already converged on 2026-12-08 18:30 UTC (pass 2 |F| 1.9e-29), and then died at the reload by the
  four-decimal name. Its states are in the lift checkout's `hp/data/lowD_states`, and its two pass records are in
  `out/lift_D3.06875_points.jsonl`, copied here from `I1231-dh370/out`. The M 384 step reruns: `solve_point` skips a pass whose
  state exists, so it plans, takes one Newton step and writes the record. `highm_check.py` takes each pass's record by M and |F|
  only, so that record's `steps_pass1` and `its` come from pass 2 twice. The points file has the passes' own values.
- Code: `~/Source/choptuik-1169md/hp` at a09ecb5d (191bf1139's `dname` fix on 490f1d63, Python only), the hpkernel of the
  md 6.9.0 build of 2026-12-04, `venv-1169`.
- `tools/predict_lift2.py inputs/rows_53d2414b7_delta_dd_lowD.csv <raw clone>`: the numbers below. Its control compares each
  change with the table's `change_from_lower_M` column (12 rows, `--mutate` makes it fail on 11).
  `inputs/rows_53d2414b7_...csv` is `hp/data/delta_dd_lowD.csv` of `wip/i1231-lift-rows` (53d2414b7, not merged).

## Predictions (written 2026-12-08 before the launch)

Estimators, not bounds: err after = err now x the ratio of two successive changes |D(M) - D(M below)|, at the same D and at
neighbouring D. A converged lift is graded against these afterwards; a miss is reported.

| Point | Runs when | Ladder | Time | err now | err after (M top against M below) |
|---|---|---|---|---|---|
| D 3.06875 | lane A, at launch | M 384 (reruns, 2700 s: plan, one Newton step, as 2666 and 2753 s at D 3.075 and 3.1), then M 512 | M 512: pass 1 41 to 59 ks (3 or 4 calls of 13.7 to 14.7 ks), pass 2 17 to 44 ks (2 to 5 calls of 8.7 ks), Newton step 2.7 ks. Total 18 to 30 h, ends 12-09 16:00 to 12-10 04:00 UTC | 2.6991e-13 (M 384 against 320) | 7.1e-16 (its own ratio 1/382) to 2.5e-15 (D 3.0475 1/117 gives 2.30e-15, D 3.05 1/110 gives 2.45e-15) |
| D 3.11875 | lane B, when `i1231-lift` ends (D 3.075 M 512, est. 12-09 08:00 to 20:30 UTC) | M 384 only, from macm3's M 320 | 8 to 12 h: passes 26 to 40 ks (dh370's M 384 passes at D 3.1, 3.06875, 3.075: 26.2, 27.9, 39.8 ks) plus 2.7 ks. Ends 12-09 16:00 to 12-10 08:30 UTC | 3.1695e-13 (M 320 against 256) | 2.9e-16 (D 3.125, 1/1093) to 6.1e-16 (D 3.1, 1/516); D 3.1125 1/818 gives 3.9e-16 |

Pass 2 at M 384 or more converged in 7 of 11 lifts on the four machines and stalled at the floor (|F| 1.2 to 2.1e-28) in 4.
A stalled pass 2 costs 45 to 58 ks more and leaves a provisional row (pass 1 only), not a value. The probability here is
about 4/11 for each point.

Numbers from `tools/predict_lift2.py`, run before the launch:

    D 3.06875, M 384 -> 512 (err now = change 320 -> 384):
      err now 2.6991e-13; own ratio change(320->384)/change(256->320) = 2.6189e-03 (1/382) -> 7.07e-16
      D 3.0475: change(384->512)/change(320->384) = 8.5185e-03 (1/117) -> 2.30e-15
      D 3.05: change(384->512)/change(320->384) = 9.0803e-03 (1/110) -> 2.45e-15
    D 3.11875, M 320 -> 384 (err now = change 256 -> 320):
      err now 3.1695e-13
      D 3.1: change(320->384)/change(256->320) = 1.9370e-03 (1/516) -> 6.14e-16
      D 3.1125: change(320->384)/change(256->320) = 1.2225e-03 (1/818) -> 3.87e-16
      D 3.125: change(320->384)/change(256->320) = 9.1521e-04 (1/1093) -> 2.90e-16
    dh370 M 384 lifts: D 3.1 passes [11154.4, 15059.0], wall 28967, overhead 2753, Newton step 2684.22
                       D 3.075 passes [19475.4, 20365.7], wall 42507, overhead 2666, Newton step 2543.72

The comment 7531854061 gave 2.3e-15 as the top of the D 3.06875 range; the D 3.05 ratio gives 2.45e-15, so the range
here is 7.1e-16 to 2.5e-15.

- `out/lift_D<D>.jsonl`: one record per lifted M; `_points.jsonl` and `.log` beside it: the solves of both passes.
- `states/`: the converged states (`lift1231_D<dname>_M<M>.npz`, pass 1 as `lift1231_p1_*`), copied by the script.
- `run.log`: the script's log (lines `lift2:` are the wrapper's); `push.log`: the pushes, one after each point.

Stop rules and the meaning of the error bar are in the issue.

## Measured

| Point | Prediction | Measured |
|---|---|---|
| D 3.06875 M 384 resume | about 2700 s (plan plus one Newton step, from the D 3.075 and D 3.1 records at load 10.8) | 4308 s, 2026-12-08 21:37 to 22:49 UTC; Newton step 4124 s (Jacobian 4086 s) at load 14.2 beside the other 5-thread lift. Record: Delta 2.6103341788421357, Delta_lo +1.2997158362655454e-18, \|F\| 1.9e-29, the stored pass 2's values. M 512 started 22:49 UTC. |

The Jacobian step scales with load: 2665 s at load 10.8 (D 3.1, one lift beside the scans), 4086 s at load 14.2 (two
5-thread lifts; the load average also counts the other jobs on the machine). The M 512 times in the table above were taken at the lighter load.
