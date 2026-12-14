# I1153-dh610/nh/D3.010875j: the D 3.010875 start (M 320, nh chart) with --junk 8, a pilot run

Machine: dh610 (unit i1153nh15j), issue https://github.com/nmoinvaz/choptuik-large-d/issues/1153.
Order: t5's hc of 03:04 UTC 13 Dec 2026. Input: `nh/D3.010875/nh310875s_D3.010875_M320.npz` (sha256 2b4012c2e9dc4e3c...), the start built on 11 Dec 10:16 UTC.
Run: `run_nh15j_pilot.sh` (pilot.py from the walk worktree at fcf6368e, the driver overlay of the junk chain, `--junk 8`, default `--junk_delta_max`, tag nh310875j).
The plain run of this start (tag nh310875, 11 Dec) is in `nh/D3.010875/`; it stopped after call 2 (|F| 4.141e-3, 3.74e-3, 6.08e-3).
`desk_nh15j.md` holds the forecasts, written before the run.

Not run. t5's hc of 03:06 UTC 13 Dec withdrew option (b): the 8 weakest vectors of this start all have a Delta entry above the default `--junk_delta_max`, so `--junk 8` removes nothing here (`desk_nh15j.md`). The unit i1153nh15j was never started. The frontier waits for t5's `pilot.py --replan --replan_all` command (re-converge 3.0110r, 3.01125r, 3.0115r on full replans, then build 3.010875 from them).
