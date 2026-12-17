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
