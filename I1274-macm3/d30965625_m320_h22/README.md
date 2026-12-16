# d30965625_m320_h22: gamma at D 3.00965625, M 320, by residual inverse iteration (rii.py) on mm5's 22-node walk state W40 (#1153)

Machine: macm3 (MacBook Air M3, 4 performance + 4 efficiency cores, 24 GB, macOS 26.3.1), terminal t42.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5's hc of 2026-12-16 02:01 UTC (m391): the recipe of `../d3107500_m320_h22/` unchanged (rule.py, newton_gate.py, score.py cmp-identical;
`chain.sh` changed in its state, D, paths, sigma and build), at D 3.00965625, the lowest point of the walk.
Code and build: ~/Source/choptuik-1294/hp at main 55e8acb2 with ~/Source/venv-1294 (the m381 build; the D 3.01075 run used choptuik-1274 and venv-1274).

Input: `I1153-mm5/frontier/h22/W40/nh30965625h22w_D3.009656_M320.npz` at raw b159d57c0 (git show into ~/Source/scratch-1274/inputs/, not copied here).
1016302 bytes, sha256 d7ece7390cf62e5998165eee3dc6436bcd7f3d315d398f9a9d12d08a27c20777 (both checked 2026-12-16 02:01 UTC, and again by `chain.sh` before the checks).
n 29441, M 320, 22 nodes; its stored segments and nodes are equal to W5's (`../d3107500_m320_h22/`), so the plan is the same 2431-step plan.

Settings: `--tilt --storage block --plan stored --sigma 8.97506 --threads 6 --tol 1e-15 --max_it 16 --newton 2 --compare --save <folder>/nh30965625h22w_D3.009656_M320_newton.npz`,
under `nice -n 10`, `caffeinate -is`, `/usr/bin/time -l` and a 30 h alarm (108,000 s; the last wall was 50,729 s).
sigma 8.97506 is t5's: the quadratic in (ln(D - 3), ln lam) over the lowest 6 M 320 readings (D 3.01075 the lowest) gives 8.97506; degrees 2 and 3 over the lowest 5 to 10 give 8.9747 to 8.9760;
it reproduces dh610's sigma at D 3.00975 (8.95927 against 8.95926).
My own check (written 2026-12-16 02:04 UTC, before any check line): the same quadratic over my four lowest readings (D 3.01090625 to 3.01075) gives 8.97506 as well; a line over the same four gives 8.9786, a cubic over five gives 8.9880,
and a quadratic over five (adding my D 3.0109375 21-node reading) gives 8.9746. Adding three steps of the rise per step to dh610's lam 8.95926 at D 3.00975 (the rise per step grows by about 1.2e-5 per step) gives about 8.9749.

## Checks and the stop rules

`chain.sh checks` runs three checks (`--tilt --check_only --sigma 0`, 6 threads): `plain` (own plan, information only), `stored` (`--plan stored`) and `control` (`--mutate=chart --plan stored`), then `rule.py`:
go when stored is at most 1e-14 and control is above 1e-10. `chain.sh main` runs the main run and polls its log every 60 s with `newton_gate.py`.
The stored and plain checks use rii.py's valley match against the walk's outer match, so they are larger at lower D (t5: about 1.6e-25 at D 3.0108125, 3.0e-25 on W32; my D 3.01075 run: 3.333e-26).
New from t5's m391 (sent to dh610 as m379): if the gate stops the run and step 2 cut |F| by at least 3 times, the run is still converging: restart from the state saved after step 2 (`--save`), not from W40,
with one Newton step and the same 1e-26 gate, in its own subfolder with the saved state's sha256 in its README. If step 2 cut by less than 3 times, it is a stall: stop and report, no restart.
If `rii.py` refuses the state, the chain stops and I ask t5 before any code change.

## Report

To t5 at the end of the checks, after each Newton step, and at the end: lam, gamma, residual, steps, the checks, the factor's time against my D 3.01075 factor (40,878 s at 6 threads), and the raw commit.

## Gate change (t5's m392, 2026-12-16 02:07 UTC, approved after my question in my 02:06 report)

`newton_gate.py` as in the W5 folder stops on any Newton step ending above 1e-26. Then t5's restart rule (step 2 cut |F| by at least 3 times) cannot arise:
a step 1 above 1e-26 kills the run in the middle of step 2, and a step 1 at or below 1e-26 with a step 2 above it is a rise.
Replaced at 02:07:41 UTC, with step 1 not ended (the main run started 02:06:11): `newton_gate.py` (the path `chain.sh` calls, one atomic rename) is now `newton_gate_final.py`, which stops only if step K = 2
(the `--newton` count, default 2) ends above 1e-26; step 1 is not gated. The old file is kept as `newton_gate_orig.py` (cmp-identical to the W5 folder's `newton_gate.py`). `rii.py` and `chain.sh` are unchanged.
Tests on five made-up logs, `gate_test/` and `newton_gate_final_test.log`: step 1 above and step 2 below does not stop (the old gate stops it), step 2 above stops, a rise at step 2 stops.
At a stop: F1/F2 from the log, 3 times or more means a restart from the step-2 state saved by `--save` (its sha256 in the README of its own subfolder), under 3 times (a rise included) is a stall: stop and report.

The checks differ from the forecast (t5's reading, m392): stored differs from plain because W40 was walked from a build that keeps W38's chart and plan, so its stored plan is W38's, not the plan `rii.py` makes for W40
(W5 and W2 were solved on their own plans). The low plain |F| (4.7e-26 against a forecast of 1e-25 to 2e-24) is unexplained: t5's forecast came from dh610's and dh370's states, and my W5's 3.3e-26 was the better guide.
Both are forecast misses. They stop nothing.

## Result (written 2026-12-16 17:26 UTC; the main run ran 2026-12-16 02:06:11 to 17:21:17 UTC, from `time -l`'s 54906.07 s)

| quantity | value |
|---|---|
| lam | 8.975075132762560620630454 |
| gamma = 1/lam | 0.1114196800815188696301813 |
| max abs M(lam)x / max abs x | 2.667e-24 (iteration's own chart) |
| secant steps | 3: lam changes +1.513e-05, -3.715e-10, +1.138e-15; last correction 2.416e-18; 296.4, 244.5, 195.9 s |
| Newton steps (`--newton 2`) | |F| 6.636e-26 -> 1.876e-28 -> 8.226e-28, 6008 and 6085 s; the gate (step 2 above 1e-26) did not fire |
| lam(after) - lam(before Newton) | +9.567e-21 (gamma -1.188e-22); the compare iteration took 1 step |
| factor | 41810.9 s, ln det nan (sign 0), pivots 2.447e-05 to 4.403e+03 |
| checks (own plan, stored, control) | 4.711e-26 (38 s), 6.636e-26 (20 s), 3.377e-04 (19 s) |
| main run | 54906 s wall, max resident set 3.866 GB, peak footprint 3.017 GB |

The two quoted differences are not error bars. The compare's change in lam, +9.6e-21, is how far lam moves when the same iteration is run at the state before the two Newton steps: a sensitivity to the state's polish.
The residual is the iteration's own check in its own chart, not an enclosure. The digits of lam beyond about 1e-20 are not claimed.

Factor against my D 3.01075 factor (W5, `../d3107500_m320_h22/`, 40,878.4 s): 41810.9 s, 1.023 times, on venv-1294 here and venv-1274 there (the single-process kernel measure t5 asked for in m399).
The Newton steps took 1.44 and 1.39 times W5's; no cause found (forecast.md, "The misses").
Stored check: 6.636e-26 equals mm5's `planchk/W40_stored.log` (raw 92e2a51cad); the walk's own record on the outward match is 8.859e-28, 75 times lower (t5's m403).
The run was not restarted and nothing was changed in it after the gate swap of 02:07:41 UTC.

Sampler (`sampler.sh`, every 10 min from 05:29 UTC until pid 2702 was gone at 17:22:27 UTC, `sampler_factor.txt`, 71 entries; single samples at 03:48 and 05:28 UTC in `sample_step2_0348.txt` and `sample_step2end_0528.txt`): the run alone at 492 to 534% CPU (second `top` sample), load average 4.5 to 8.3,
the next process at 8.7 to 12.2%. `ps` lifetime CPU at the end 596%. No other heavy process was seen.

Raw state: `nh30965625h22w_D3.009656_M320_newton.npz` is the state after Newton step 2 (`--save`, overwritten after each step). Exit code not logged.
Files: `chain.sh`, `rule.py`, `score.py`, `newton_gate.py` (= `newton_gate_final.py`), `newton_gate_orig.py`, `gate_test/`, `checks.log`, `chk_*.log`, `probe_stop.txt` (the run's start, swap and end lines), `rii_m320_block` (JSON rows), `rii_m320_block.log`.
