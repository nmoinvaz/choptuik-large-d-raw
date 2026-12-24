# I360-macm3-m9cert: pilot of the point certificate at nine harmonics (#360)

Machine: macm3 (MacBook Air M3). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/360.

Nothing here is a certificate. Code: branch `wip/i360-cert9` (`solver/proof/m9_pilot.py`); the wrappers of this run
are in `scripts/`. `newton/`: m7_zero_mp.py records at M = 9. `pilots/`: probe, charts and 400-step box pilots.
`logs/`: each command with its exit code. `forecast.md`: the forecasts and their scores.
Added last: the longer box pilots (`pilots/growth*`, stopped by hand, no result files), the estimates of the test's
terms (`logs/{margins,split,first_order,estimate}.out`), the start-data bound at a smaller r0 (`logs/eta_r0c*.out`)
and the kit (`kit/kit_m9.sh`), of which only the centre check and one finite-difference point have run.
`REPORT.md` is the task's report and `P6_8.8.md` the proposed note text. `scripts/compare_o28.py` compares
`pilots/m7_ord28.json` with `I360-dh610/order_pilot/ord28.json`. `pilots/probe9_after.json` is the probe rerun after
`m9_pilot.py` moved to mpmath's elementary functions.
