# I1274-dh170/d300915625_a320_h22: gamma at D 3.00915625 on W56's stretched-grid state at M' 320 (#1302 stage 2 A320), 22 nodes

Machine: dh170 (i7-7700, 4 cores / 8 threads, 32 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), hc m493, 20 Dec 2026, registered with forecasts and gate in #1274 comment 7881942508: gamma at D 3.00915625 (W56) on #1302's stretched-grid state at M' 320, 22 nodes. Purpose: gamma on a Delta whose M error is about 3e-11 (F734), against 7.6e-6 for the uniform M 320 state that `../d300915625_m384_h22/` measured against (F716, F749). dh370 runs the same state at M' 256 at the same time (`I1274-dh370/d300915625_a256_h22`) for this row's err.
The recipe is `../d300915625_m384_h22/`'s unchanged (checks plain, stored and control; `rule.py` and its thresholds; `gate.sh`; `--newton 2 --compare`; block storage; stored plan; worktree choptuik-m937 with venv-m937; `nice -n 10`; 4 threads) except the state, M' 320, the paths, sigma 9.06181, output names `rii_a320_block` and `d300915625_a320_h22_newton.npz`, `timeout 48h`, units `i1274s320` (run) and `i1274s320g` (gate), and the one change to `gate.sh` below. Another session of t5's runs short perf benchmarks on dh170 (user units such as cbw-kaby.service) and may freeze my unit for one; it tells t5 first. I leave them alone and report a gap in my logs.

## Change of the gate (t5, hc m493)

Step 1 of `gate.sh` stops the unit only if it cuts max abs F by less than 3x AND max abs F after it is above 1e-26 (m489's rule stopped on the cut alone). Step 2 is as before: at most 1e-26 passes and the factor goes on; above it the unit stops before the factor, no restart, and I report to t5. Reason (registration comment): these states start near 1e-27, where a 3x cut is not expected. `gate.sh` here is the m384 folder's with that change, tested on fake logs before the launch: no cut and at most 1e-26 goes on; no cut and above 1e-26 stops; step 2 above 1e-26 stops; a cut under 3x above 1e-26 stops. The AGENTS.md floor rule still applies.

## Input

`I1302-dh610/stage2/a320w56_D3.009156_M320.npz` at raw 1cf330b14 (extracted by `git show 1cf330b14:` after a fetch; kept out of this folder as `~/Source/i1274-scratch/in_W56_a320.npz`).

- sha256 69f381d664fd7884fd65ede9c76d9b7d1ef2b4b42635f9b262682f2476ad1928, 997070 bytes: both equal the order's, checked 06:34 UTC 20 Dec before anything ran.
- D 3.00915625, M' 320, map [1.94, 0.42] (`map_planned` true), designed tilted chart (A 0.00145, kappa 5.5; h, hp stored), valley [0.005, 0.02], 22 nodes, 5639 steps in the stored plan (21 segments), solved to |F| 6.27e-28 on that plan (t5).
- Delta 2.0509519258698727.
- The check lines must print `map [1.94, 0.42]` and `chart designed`; with map None or another chart I stop and report.

## Tool and settings

`hp/i1274/rii.py` from the worktree `choptuik-m937` (main 937cee01c), venv `venv-m937`, `nice -n 10`, `timeout 48h`, 4 threads.
Checks, each `--tilt --check_only --sigma 0`: `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`), then `rule.py` (go: stored at most 1e-14, control above 1e-10). Main run: `--tilt --storage block --plan stored --sigma 9.06181
--threads 4 --tol 1e-15 --max_it 16 --newton 2 --compare --save d300915625_a320_h22_newton.npz`.
Report: at the Newton gate and at the end.

## The stored check's 1.134e-26 against t5's 6.27e-28 (t5, hc m495; checked 06:40 UTC 20 Dec)

The three checks print `match 6` and read 1.134e-26 on the stored plan; t5 gave 6.27e-28 (the solver's own value, pilot.py on dh610). t5's m495, verbatim:

> Known cause, to confirm: rii.py checks with --match valley (the valley's inner node), while the walk solver (pilot.py) evaluates |F| with match_node null. On 2026-12-15 macm3 met the same gap on W5 (3.333e-26 against 9.97e-28), and --match out reproduced the solver's value on any build and thread count (raw I1274-macm3/d3107500_m320_h22/README.md, a30b06386). Please run one more check beside the main run, at 2 threads under nice -n 19 so the main run is barely touched: the stored check's command with --match out added (--tilt --check_only --sigma 0 --plan stored --match out --threads 2), into chk_out.log. Expected |F| close to 6.27e-28. Record the result and this explanation in the README with your gate push. If it does not come out near 6.27e-28, report at once; the main run goes on either way, since its --newton 2 steps converge the state in rii's own arrangement and the step-2 bar of 1e-26 decides.

Result: `check_out.sh` (unit `i1274s320c`, nice 19, 2 threads, beside the main run, 06:38 to 06:40 UTC) printed `map [1.94, 0.42] match None ... chart designed plan stored; |F| 6.270e-28` (128 s), equal to t5's 6.27e-28 to its three digits. So the 1.134e-26 is the evaluation at match node 6 against the solver's match null; the state is as solved. Files: `check_out.sh`, `chk_out.log`, `checks_out.log`. The main run uses match 6 (the recipe), so its Newton steps start from 1.134e-26.

## Freeze of unit i1274s320 by the other session (t5, hc m497)

t5's m497: the other session on dh170 freezes `i1274s320` (`systemctl --user freeze`) for a benchmark from about 07:50 to about 08:12 UTC; a thaw guard unfreezes it by 08:22 UTC at the latest; the process is not killed or restarted; record the exact frozen interval (FreezerState and the log gap) and subtract it from the step and wall times; if still frozen at 08:25 UTC, report at once.

Journal (user manager), UTC: `i1274s320.service: Unit now frozen.` at 07:40:18 (23:40:18 PST), 10 min before the stated 07:50, together with `Started thaw-guard-i1274s320.timer` (`OnActiveSec=32min`, next elapse 08:12:18 UTC). `FreezerState=frozen`, cgroup.events `frozen 1`, read at 07:40:23. I started `i1274s320j` (journal follower, `freeze_journal.log`) at 07:40:31 to catch the thaw line. Main run before the freeze: 1 h 03 min 06 s elapsed (process etime at 07:40:23), in Newton step 1.

Thaw: `i1274s320.service: Unit now thawed.` at 08:00:33 UTC (00:00:33 PST), when the thaw guard timer was stopped (the other session thawed it before the guard's 08:12:18). `FreezerState=running` at 08:00:44, units `i1274s320` and `i1274s320g` active, process pid 3428727 alive (state S, not killed or restarted).
Frozen interval: 07:40:18 to 08:00:33 UTC = 1215 s (20 min 15 s). The log gap is read from the Newton step lines when they print; every step, factor and wall time reported for this run subtracts 1215 s. Elapsed time before the freeze: 3,786 s (06:37:17 to 07:40:18 is 3,781 s of the main run). Step 1 forecast: about 09:50 UTC + 1215 s = about 10:10 UTC; the gate (step 2) about 13:25 UTC; the end about 03:30 UTC 21 Dec.

t5's m498 (correction to m497): the freeze ran 07:40:18 to 08:00:33 UTC (20 min 15 s), per the other session, 10 min earlier than announced; use these times and subtract 1215 s; the unit is thawed and running. A second freeze of about 15 min may come later today; t5 will tell first. These are the times recorded above from the journal, so nothing changes.

t5's m499: the other session freezes `i1274s320` again from about 08:09 to about 08:26 UTC (thaw guard by 08:41); record the exact interval from the journal and subtract it; if still frozen at 08:45 UTC, report at once. The journal follower `i1274s320j` (`freeze_journal.log`) stays on for it.

Second freeze (journal, UTC): `Unit now frozen.` 08:08:14 (00:08:14 PST), `Unit now thawed.` 08:24:09 (00:24:09 PST; the guard timer, due 08:40:14, was stopped by the other session). Frozen 955 s (15 min 55 s). `FreezerState=running` at 08:24:18, units active, process alive. Total frozen so far 1215 + 955 = 2170 s; every step, factor and wall time reported for this run subtracts that (and any later freeze). New forecast: step 1 about 10:26 UTC, gate about 13:41 UTC, end about 03:46 UTC 21 Dec.

t5's m500: the second freeze ran 08:08:14 to 08:24:09 UTC (955 s), per the other session, which will not freeze dh170 again today; total frozen 1215 + 955 = 2170 s. Same as the journal times above.

## Result

DONE 01:08:23 UTC 21 Dec, exit 0 (started 06:37:17 UTC 20 Dec; 66,666 s by the clock, 64,496 s net of the 2170 s frozen by the other session).

| quantity | value |
|---|---|
| lam | 9.0617644258760983132 |
| gamma = 1/lam | 0.11035378464976143268 |
| sigma | 9.06181 (4.56e-5 above lam) |
| iterations | 4 (6, 5, 4, 4 evaluations); corrections 1.263e-5, 3.646e-12, 4.918e-17, 1.352e-21 |
| max abs M(lam)x / max abs x | 5.427e-27 |
| lam(after Newton) - lam(before) | +2.440e-23 (gamma -2.972e-25); one more iteration, 4 evaluations, correction 4.355e-26 |
| Newton | step 1 1.134e-26 to 3.416e-28, dDelta -2.117e-31, 11,582 s logged (9,412 s net of the freezes); step 2 3.416e-28 to 5.901e-28, dDelta +2.318e-31, 9,336 s |
| factor | 44,782 s, pivots 3.40e-5 to 4.80e3 |
| iterations seconds | 235.7, 194.3, 159.5, 156.5 (the step after Newton 157.6) |
| peak resident set | 3.107 GB (3,107,308 kbytes) |
| cpu | user 255,202.4 s + system 23.1 s, 382% of the wall |
| lam(a320) - lam(M 384, 9.0617763362642870333) | -1.191e-5 (gamma +1.450e-7) |
| gamma(a320) - gamma(M 320 uniform, 0.1103558336) | -2.049e-6 |

Gates: the checks went (rule go, control 2.983e-5); gate 1 went on (cut 33x), gate 2 passed (5.901e-28 at most 1e-26). Step 2 did not cut |F| (it rose 1.7x): the floor of rii's arrangement (match 6; the solver's own evaluation, `--match out`, reads 6.270e-28 on the input). The registered lam 9.0618051 is not met: the reading is 4.07e-5 below it, outside the 2.9e-5 band for "follows Delta". Freezes: 07:40:18 to 08:00:33 and 08:08:14 to 08:24:09 UTC (2170 s), see above; nothing else in the log gaps. Output `d300915625_a320_h22_newton.npz` (sha256 5a5b3575574f7413...). The forecast and its scores are in `forecast.md`.

zlib-ng benchmark (t5, hc m505): the other session's inflate benchmark ran on CPU 3 from 2026-12-21 01:08:59 to 01:25:17 UTC. This run ended at 01:08:23 UTC (exit 0), so the benchmark came after the run and did not overlap it.
