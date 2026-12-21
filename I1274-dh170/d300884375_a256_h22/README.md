# I1274-dh170/d300884375_a256_h22: gamma at D 3.00884375 (W66) on #1302's stretched-grid state at M' 256, 22 nodes

Machine: dh170 (i7-7700, 4 cores / 8 threads, 32 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), hc m503, 21 Dec 2026: gamma at W66 (D 3.00884375) on the stretched grid at M' 256, 22 nodes. dh370 reads the same point at M' 320, so the pair gives W66's M' error. Written 2026-12-21 01:18 UTC before any check line; `forecast.md` the same.

## Hold

t5's m503: the zlib-ng session has dh170 for a benchmark (needs CPU 3 idle). No process on dh170 until t5 sends GO (about 01:55 UTC at the latest): prepare files only, no python, no builds. This folder's files, the input and the scripts were made with `git show`, `sed`, `sha256sum` and a text editor only; the push below used `push_raw_nopy.sh` (the push script without `make_index.py`), so INDEX.md is not updated by it. The run starts at GO.

## Input

`I1302-dh610/stage3/seed/a256w66_D3.008844_M256.npz` at raw origin/main (last commit of that path 9efceff75), the stage 3 seed's converged M' 256 solve made with map_start.py on arctan s0 1.94, L 0.42. Copied with `git show origin/main:<path>` to `~/Source/i1274-scratch/in_W66_a256.npz` (outside this folder).

- sha256 7f703c77a41b44492c96ef29717344e0d42ed65e3f6f5695884864d03dfe3f47, 818078 bytes.
- From the seed's json: D 3.00884375, M 256, Delta 2.0458041126837380, |F| 2.198e-27 (match null), 708 tilted steps, own plan 518 steps, converged by the seed's chord steps, `a256w66_D3.008844_M256.json`.
- The check lines must print ` M 256 map [1.94, 0.42]` and `chart designed`; otherwise the chain stops and I report.

## Recipe

dh370's `I1274-dh370/d300915625_a256_h22` (chain.sh, gate.sh, rule.py and the guard on every check line) on my W56 M' 320 build and settings: `hp/i1274/rii.py` from worktree `choptuik-m937` (main 937cee01c), venv `venv-m937`, `nice -n 10`, 4 threads, `timeout 24h`.
Checks, each `--tilt --check_only --sigma 0`: `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); `rule.py` unchanged (go: stored at most 1e-14, control above 1e-10; plain is information). Main run: `--tilt --storage block --plan stored --sigma 9.1179 --threads 4 --tol 1e-15 --max_it 16 --newton 2 --compare --save d300884375_a256_h22_newton.npz`.
sigma 9.1179 (t5): uniform M 320 at W66 gives lam 9.11774, and at W56 the stretched grid sat 1.68e-4 above uniform M 320.
Gate (`gate.sh`, t5 m494): step 1 stops the unit only if it cuts max abs F by less than 3x AND max abs F after it is above 1e-26; step 2 passes at most 1e-26 and the factor goes on, above it the unit stops before the factor, no restart, and I report. The AGENTS.md floor rule applies.
Units: `i1274s256` (chain.sh) and `i1274s256g` (gate.sh). Stop and report at once: any stop rule, lam needing more than 6 iterations, lam more than 0.01 from sigma.
The stored check will read about 19 times the state's own 2.198e-27 (rii checks with `--match valley`; t5 m495 for W56: `--match out` gives the solver's value); I do not run the `--match out` check unless t5 asks.
Report to t5 at the Newton gate and at the end (lam, gamma, iterations, correction, residual, Newton and factor times, wall, cpu, peak rss, raw commit); post the result on #1274 and leave it open; push raw at the gate and at the end.

## Freezes of unit i1274s256 by the zlib-ng session (t5, hc m506)

t5's m506 (about 01:32 UTC): within 20 minutes the zlib-ng session freezes `i1274s256` (`systemctl --user freeze`) for about 10 minutes for a benchmark on CPU 3; a thaw guard unfreezes it by 25 minutes at the latest; `i1274s256g` is left alone; nothing is killed or restarted. t5 will send the exact times; I record the journal's interval (`journalctl --user`, `Unit now frozen/thawed`, follower `i1274s256j`, log `freeze_journal.log`) and subtract it from the step and wall times, as on W56.

Freeze 1 (journal, UTC): `i1274s256.service: Unit now frozen.` 01:41:31 (17:41:31 PST) with `Started thaw-guard-i1274s256.timer`; `Unit now thawed.` 01:48:29 (17:48:29 PST), the guard timer stopped by the other session. Frozen 418 s (6 min 58 s). `FreezerState=running` at 01:48:32, units `i1274s256` and `i1274s256g` active, nothing killed or restarted. Total frozen so far 418 s; step and wall times reported for this run subtract it (and any later freeze). Main run elapsed before the freeze: 14 min 8 s (01:27:23 to 01:41:31). The Newton gate forecast moves from about 03:50 UTC to about 03:57 UTC.

t5's m507: the freeze ran 2026-12-21 01:41:32 to 01:48:29 UTC (417 s) per the zlib-ng session; the journal reads 01:41:31 to 01:48:29 (418 s). The 1 s is the two sessions' rounding of the start; I subtract the journal's 418 s, which is within 1 s of t5's 417 s (read 417 s for t5's figure).

## Result

Run 01:27:23 to 11:04:10 UTC 21 Dec 2026, exit 0 (units `i1274s256`, gate `i1274s256g`). Input sha256 7f703c77...3f47. Log times; the freeze of 418 s (01:41:31 to 01:48:29, inside Newton step 1) is subtracted where stated.

- lam = 9.1179371731396308119 at sigma 9.1179 (sigma 3.72e-5 below it); gamma = 1/lam = 0.10967392964122216596 at D 3.00884375, M' 256, 22 nodes, map [1.94, 0.42], chart designed.
- 4 iterations to tol 1e-15 (6, 5, 4, 4 evaluations; corrections 9.701e-06, 2.160e-12, 2.681e-17, 6.029e-22); max abs M(lam)x / max abs x = 1.907e-27.
- Checks: stored = plain 2.876e-26, control 1.912e-4, rule go at 01:27:23.
- Newton: step 1 2.876e-26 to 8.946e-28 (dDelta -4.098e-31, 4,885 s logged, 4,467 s net of the freeze), step 2 to 8.362e-28 (dDelta +3.306e-31, 4,446 s). The post-Newton step moved lam by +9.113e-24 (the log prints lam(after) - lam(before) -9.113e-24, gamma +1.096e-25).
- Factor 24,689 s (pivots 4.62e-05 to 4.45e+03, sign +0). Iterations 142.3, 119.4, 96.7, 95.5 s; the final one 95.7 s.
- Wall 34,606 s logged, 34,188 s net of the freeze; user 134,832.6 s + system 25.3 s (390%); peak resident set 2.002 GB.
- Against uniform M 320 at W66 (lam 9.11774): +1.972e-4. dh370's M' 320 reading of the same point gives the M' error of W66 (hc t5).
- Forecast scored in `forecast.md`: every row inside its range; point misses on lam, iterations, factor and seconds per iteration.
