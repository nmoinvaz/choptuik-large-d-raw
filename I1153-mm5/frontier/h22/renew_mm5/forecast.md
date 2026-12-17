# Forecast for the chart renewal (t5 m419, order changed by m424: the renewal runs before the SME A/B)

Written 2026-12-17 01:32 UTC, BEFORE step 3 (the stub test), step 4 (DRY) and step 5 (the run). W57 and W58 have not ended yet, so the renewal's own start time is not known. Machine load at writing: 1-minute average 30 to 35 on 18 cores (venv-weil jobs of another session, plus W57 and W58 at 10 threads each); the lanes' calls ran +25% since about 23:20.
Basis: README.md of the folder (cost table, bars), the three trials of 2,263 to 2,339 s per solve, and the lanes' loaded calls (2,300 to 2,900 s).

| Row | forecast |
|---|---|
| step 3 stub test | rc 0 and "all cases judged as expected": P 0.9; 150 s (90 to 400 s) on this loaded machine (128 s on the Air) |
| step 4 DRY | first line names anchors 54..59, ends "RENEW dry: every step printed, nothing run", no "DRY: would STOP": P 0.9; the one risk is the preflight's walk-check test of W57 and W58 |
| design build (W58, march_rn.py --at_z1) | exits 0, gate passes, "(plan predicted state)": P 0.9; model margin 5.7e-4 (4.5e-4 to 6.5e-4); state 0 max\|F\| 3e-4 (5e-5 to 1e-3) |
| controls (sign, zero, keep) | each rc 1 with its FAIL line: P 0.95 |
| builds, all 23 march calls | 25 min (18 to 45) at 4 threads under the present load; 20 min unloaded |
| each solve | one Newton call and chords; calls 1 (1 to 2); final \|F\| 3e-27 (1e-28 to 1e-26): P 0.85 that all six meet 1e-26; wall 3,000 s (2,300 to 4,500) |
| three pairs | 2.7 h (2.1 to 4.0) |
| plan check (planchk, six points) | rc 0: P 0.9; own \|F\| 5e-27 (1e-28 to 1e-24) |
| one chart (chart_same.py) | rc 0, control rc 1, old against new rc 1: P 0.95 |
| offsets: O2 (2.2e-9 to 9.2e-9) | each offset 4.5e-9 (4.2e-9 to 4.9e-9): P 0.85 |
| offsets: O1 \|d5\| <= 5e-11 | \|d5\| 4e-12 (1e-12 to 2e-11): P 0.85 |
| RENEW yes | P 0.65 overall; start to RENEW yes 3.4 h (2.7 to 5.0) |
| W59 (lane B, FIRST_CTL=1) | build passes B1, B2, KEEP: P 0.85; first walk check yes with both controls printing no: P 0.8; call count 1 to 2 |

## Steps 3 and 4 scored, and the schedule rows restated before step 5 (04:55 UTC 2026-12-17)
| Row | forecast | actual | |
|---|---|---|---|
| step 3 stub test | rc 0, all judged as expected P 0.9; 150 s (90 to 400) | rc 0, 26 ok, 407 s | rc hit, wall MISS by 7 s (slow) |
| step 4 DRY | passes P 0.9 | rc 0 at 04:55:24 to 04:55:25; first line "anchors 54..59 (W53..W58)", last line "RENEW dry: every step printed, nothing run", 0 "would STOP" | hit |
The one risk I named (the preflight's walk-check test of W57 and W58) did not fire. Not in the forecast: under the m431 layout point_check.sh needs a one-file view of W57 and W58 for its own run; the renewal's own point check runs on chart2/W<n>/, which holds one solved .npz per point, so it is unaffected.
Restated now, before step 5: the machine is quiet (1-minute load 6, the venv-weil jobs gone), where the rows above assumed 30 to 35. The W58 rerun's call 1 took 1,855 s at load 8 against 3,036 s at load 25 to 32 for W57's. Rows that scale with load, new values: builds 18 min (13 to 30); each solve 2,300 s (1,800 to 3,200); three pairs 2.2 h (1.7 to 3.2); start to RENEW yes 2.8 h (2.2 to 3.9). All other rows stand. The load can rise again when the other session's jobs return.

## Step 5 stopped at its first bar, scored 05:00 UTC 2026-12-17
Started 04:55:48, ended 04:57:49 with "RENEW no point 59 design: build gate: state 0 max|F| 2.063e-03 is above 0.001" (chart2/renew_stop.txt). The six re-chart builds, the six solves and every later step did not run; the lanes stay stopped.
| Row | forecast | actual | |
|---|---|---|---|
| controls sign, zero | each rc 1 with its FAIL line, P 0.95 | rc 1, rc 1, one B1: FAIL line each (04:56:10, 04:56:30) | hit |
| design build exits 0, B1 and B2 pass, "(plan predicted state)" | P 0.9 | rc 0; B1 pass, margin 5.9528e-04 (bar 4e-4); B2 pass, difference 3.0e-10; "(plan predicted state)" | hit |
| design margin | 5.7e-4 (4.5e-4 to 6.5e-4) | 5.9528e-4 | hit |
| design state 0 max\|F\| | 3e-4 (5e-5 to 1e-3), implicit in "gate passes" P 0.9 | 2.063e-3 | MISS, 2x above the range's top and above the 1e-3 bar |
| builds wall | 18 min (13 to 30) | design 2 min 1 s (build 78 s) | not reached, not scored |
My basis for the state 0 range was the three earlier design builds (W13, W16, W19 new-chart: 3.4e-4, 4.0e-4, 5.2e-4) and the lanes' kept-chart builds (3e-5 to 6e-5). I did not allow for growth over the 39 points since W19.
