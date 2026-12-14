# d31090625_m320_h22: gamma at D 3.01090625, M 320, by residual inverse iteration (rii.py) on the 22-node state of h22 (#1153)

Machine: mm5 (macmini-m5-pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), hc at 05:58 UTC on 2026-12-14: the same `rii.py` run as `../d31090625_m320/` (chart checks with their control, 2 Newton steps, `--compare`) on F's 22-node state, on the 10 free threads, beside R1 and R2 of #1153 h22 (8 threads). It measures what the horizon node does to gamma. t5's pass: chart control fires, Newton |F| at the floor (below 1e-26), iterations to 1e-15. t5's forecast: |gamma22 - gamma21| 1e-7 (1e-9 to 3e-6), wall about 19,700 s.

Written 2026-12-14 06:00 UTC, before any check line. `forecast.md` was written at the same time.

## Input

`I1153-mm5/frontier/h22/F/nh31090625h22_D3.010906_M320.npz` (F of #1153 h22: the 21-node state of `../d31090625_m320/` with the 22nd node at x 0.9875, converged at call 4, |F| 1.23e-27).

- sha256 c5a5eb4f1c213f64121eb15732416022621a7be4d40cbd819a5439ebf5f63a81 (1016514 bytes)
- D 3.01090625, M 320, tilted chart, 22 nodes, 2431 tilted steps (the plan the state was solved on).
- Delta22 2.0788489955216160626105839746405675896868180412162; it is 1.2517360776e-6 below the 21-node Delta.

## Tool and settings

`hp/i1274/rii.py` from the worktree `choptuik-1153m` (main 449a5924), venv-1274, `nice -n 10`, `timeout 48h`, through `jobm3.sh`; no code changed.
The settings are those of `../d31090625_m320/`: `--tilt --storage block --sigma 8.773959193417163 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save`.
One difference, decided before the first check and flagged to t5 at the same time: the main run adds `--plan stored`.

- Why. For the 21-node state the plan `rii.py` builds itself (`--plan own`) had 2431 tilted steps, the same as the plan the state was solved on, and the two checks read the same |F| (6.269e-29). For F, `h22`'s pilot printed "the converged state's own plan: 1666 tilted steps, 2431 used". `rii.py`'s docstring says a fresh plan can differ from the stored one by far more than the state's floor (6.4e-7 against 8.8e-28 at D 3.011, M 320). The state is a solution on its 2431-step plan; on its own plan the check can read far above 1e-14, and the main run would then also change the discretization. `--plan stored` makes the gamma22 - gamma21 difference the horizon node alone, on one step plan. Jobs 5b and 6 of this issue ran `--plan stored` already.
- The stop rule keeps its two thresholds, on the plan the main run uses: the stored-plan check at most 1e-14, the control (`--mutate=chart --plan stored`) above 1e-10. The check on the own plan (`plain`) is recorded as information only.

## Checks and the stop rule

`chain.sh` runs three checks (`--check_only --sigma 0`): `plain` (own plan), `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`), then applies `rule.py`: go when stored is at most 1e-14 and control is above 1e-10; otherwise it logs "stop" in `probe_stop.txt` and does not start the main run. `rule.py` was tested on the checks of the 21-node job (go) and on two broken copies (a control of 1e-12 and a stored of 1e-9; both stop), see `rule_test.log`.
If `rii.py` refuses the 22-node state (a crash or "the state stores no plan"), the chain stops there and I ask t5 before any code change.

## Checks (06:01 UTC)

plain 1.234e-27, stored 1.234e-27, control 2.289e-04, rule: go. The own-plan check reads the same as the stored one, so the reason given above for \`--plan stored\` (an own plan far from the stored one) did not show in the check; whether the two plans have the same steps was not tested. t5 accepted \`--plan stored\` at 06:00 UTC. The main run started 06:01.
