# I1274-dh170/d300734375_a320_h21: gamma at D 3.00734375 (W114) on #1302's stretched-grid state at M' 320, 21 nodes

Machine: dh170 (i7-7700, 4 cores / 8 threads, 32 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), hc m508, 21 Dec 2026: gamma at W114, the lowest D so far, on the stretched grid at M' 320. Written 2026-12-21 11:11 UTC before any check line; `forecast.md` the same.

## Wait

t5's #360 x86 rerun (unit `i360-x86c`, 2 processes, about 1 h) runs on dh170 first. My checks start after it ends (`wait-arriba unit i360-x86c`); I do not touch that unit or its folder. No GO is needed after the folder is registered in raw.

## Input

`I1302-dh610/stage4/walk/w114s4_D3.007344_M320.npz` at raw origin/main (commit e31035bb3), the stage 4 walk's converged state. Copied with `git show origin/main:<path>` (no pull in the shared clone) to `~/Source/i1274-scratch/in_W114_a320.npz`, outside this folder.

- sha256 8ea6d18c02285a5a84bfc29756159e4c441224d63c9c402f2a852527bc43cdb3 (equals t5's), 934770 bytes.
- From the seed's json: D 3.00734375, M 320, Delta 2.0203517563473588 (string 2.0203517563473586500900967576777868450441510512576), |F| 9.841e-28 (match null), 470 tilted steps, own plan 468 steps, from the state `w112s4_D3.007406_M320.npz`, 2 steps, 5,902 s on 9 threads, peak 1,559 MB.
- The check lines must print ` M 320 map [1.94, 0.42]` and `chart designed`; otherwise the chain stops and I report.

## Recipe

The W66 run's (`../d300884375_a256_h22`) chain.sh, gate.sh and rule.py with the names, M 320 in the guard, sigma 9.413 and `timeout 36h`. `hp/i1274/rii.py` from worktree `choptuik-m937` (main 937cee01c), venv `venv-m937`, `nice -n 10`, 4 threads.
Checks, each `--tilt --check_only --sigma 0`: `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); `rule.py` unchanged (go: stored at most 1e-14, control above 1e-10; plain is information). Main run: `--tilt --storage block --plan stored --sigma 9.413 --threads 4 --tol 1e-15 --max_it 16 --newton 2 --compare --save d300734375_a320_h21_newton.npz`.
sigma 9.413 (t5): stretched M' 320 lam at W98 9.309765 and at W102 9.335171, slope about 0.0064 per W and rising, so W114 near 9.411 to 9.415.
Gate (`gate.sh`, t5 m494): step 1 stops the unit only if it cuts max abs F by less than 3x AND max abs F after it is above 1e-26; step 2 passes at most 1e-26, above it the unit stops before the factor, no restart, and I report. The AGENTS.md floor rule applies.
Units: `i1274s320` (chain.sh) and `i1274s320g` (gate.sh). Stop and report at once: |lam - sigma| above 0.01, more than 6 iterations, or the Newton gate failing.
Freezes by the zlib-ng session: I record the journal's `Unit now frozen/thawed` interval (follower `i1274s320j`, log `freeze_journal.log`) and subtract it from the step and wall times.
Report to t5 when the checks and the chart rule are in, at the Newton gate (raw hash and check lines) and at the end; post the result on #1274 and leave it open; push raw at the gate and at the end.

## Newton gate (17:58 UTC 21 Dec)

Gate passed at 17:58:03 UTC: step 1 |F| 9.841e-28 -> 3.467e-28 (dDelta -5.285e-31, 8,682 s, ran alone), step 2 -> 1.306e-27 (dDelta -3.440e-31, 13,275 s). No freeze by the zlib-ng session so far (`freeze_journal.log` empty).
Other job on the machine: from 14:40 UTC (06:40 PST) the unit `voynich-t428` (another project's session, `nice -n 10`, 4 `anneal` processes at about 95% CPU) shares the four cores with this run (load average 8); step 2 ran beside it for 3 h 18 min and cost 1.53 times step 1. Not touched; reported to t5. The factor and the iterations are slowed by it for as long as it runs.

t5's m518: leave `voynich-t428` alone (another project's session; its jobs are never paused or moved here); the factor runs on the shared cores and the 36 h timeout covers the slow case. Step costs: step 1 8,682 s alone (11:51 to 14:16 UTC), step 2 13,275 s beside `voynich-t428` (from 14:40 UTC). Report to t5 when the factor ends and when gamma is taken.

## Result

Run 11:51:27 UTC 21 Dec to 13:44:43 UTC 22 Dec 2026, exit 0 (units `i1274s320`, gate `i1274s320g`, freeze follower `i1274s320j`; no freeze by the zlib-ng session). Input sha256 8ea6d18c...cdb3. Log times; nothing subtracted.

- lam = 9.4135070544960381406 at sigma 9.413 (sigma 5.07e-4 below it); gamma = 1/lam = 0.10623033415823323423 at D 3.00734375, M' 320, 21 nodes, map [1.94, 0.42], chart designed.
- 5 iterations to tol 1e-15 (7, 5, 5, 4, 4 evaluations; corrections 1.039e-04, 4.139e-10, 2.840e-13, 2.176e-16, 1.663e-19); max abs M(lam)x / max abs x = 1.807e-23. The post-Newton step moved lam by -9.815e-20 (the log prints lam(after) - lam(before) +9.815e-20, gamma -1.108e-21).
- Checks: stored = plain 9.841e-28 (the walk's own |F|, `match 5`), control 3.259e-5, rule go at 11:51:27.
- Newton: step 1 9.841e-28 to 3.467e-28 (dDelta -5.285e-31, 8,682 s, alone), step 2 to 1.306e-27 (dDelta -3.440e-31, 13,275 s, beside `voynich-t428` from 14:40 UTC).
- Factor 70,098 s (pivots 3.59e-05 to 4.37e+02, sign +0), beside the other project's `voynich-*` units for most of it (list in `forecast.md`). Iterations 283.0, 181.9, 180.1, 143.9, 147.3 s; the final one 144.7 s.
- Wall 93,195 s (25 h 53 min 15 s); user 363,377.0 s + system 94.4 s (390%); peak resident set 2.986 GB (kbytes 2,985,544).
- The result file `d300734375_a320_h21_newton.npz` is in this folder.
- Forecast scored in `forecast.md`: misses on the stored check, the Newton step cost, the factor, the wall, the end, the largest pivot and the points of lam and iterations.
