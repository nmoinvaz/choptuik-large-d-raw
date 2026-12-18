# I1274-macm3/d300928125_m320_h22: gamma at D 3.00928125 on the walk state W52, M 320, 22 nodes

Machine: macm3 (MacBook Air M3, 4 performance + 4 efficiency cores, 24 GB, macOS 26.3.1). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5's hc m476 of 2026-12-17: the recipe of `../d30965625_m320_h22/` (W40) with t5's stop rules below, at D 3.00928125, 6 threads, `nice -n 10`, `caffeinate -is`, 48 h alarm (172,800 s).
Why this point (t5): the widest gap in the walk's gamma readings, between W47 (D 3.0094375, dh170) and W56 (D 3.00915625, dh370).
Written 2026-12-17 16:57 UTC, before any check line; `forecast.md` the same.

## Input

`I1153-mm5/frontier/h22/W52/nh30928125h22w_D3.009281_M320.npz` (raw ed0f6eb81, read from the push worktree at origin/main b85e274e9; copy in `~/Source/scratch-1274/inputs/`, not in this folder).
1016306 bytes, sha256 bb4e88c7a6c5aa37350005b167db16ce1874ef40eb2afd83f101d8a39a74c19b; `probe_stop.txt` has the hash `chain.sh` read (t5 gave the prefix bb4e88c7a6c5aa37 and the size; checked by hand on 2026-12-17 and again by `chain.sh` before the checks and before the main run).
Walk record (mm5): D 3.00928125, M 320, 22 nodes, 2431 tilted steps in the stored plan (the own plan has 2839), converged at 4 steps, |F| 5.112e-27, 7259 s.

## Code and kernel

- `hp/i1274/rii.py` from main b148eb55 (2026-12-17 08:29 PST), in the detached worktree `~/Source/choptuik-1274w52` (the checkout `~/Source/choptuik-large-d` was fast-forwarded to the same commit; the run does not use it, so a later pull cannot change it).
  main's rii.py differs from the one the W5 and W40 runs used only by the extraction of `build()` (63f23238); its imports `mode_matched.py`, `i1274/tilt_det.py`, `raw_out.py`, `tau_map.py` are unchanged from 8259d1c4.
- Kernel: `~/Source/venv-1274`, hpkernel (cp314, arm64) installed 2026-12-12 00:57 from `~/Source/choptuik-1274/hp/dist/hpkernel-0.1.0-cp314-cp314-macosx_11_0_arm64.whl`, built from `choptuik-1274` at **8259d1c4** (`i1274: save rii.py's state after each Newton step`).
  That commit is the tip of the branch feat/tilt-inward and is not an ancestor of main; main has it as 7e255a04..eca4d8dc (rebased), and main's hp/src has changed since (model.rs, series_split.rs, ...). The W2 and W5 runs used the same kernel, so this run is comparable with them bit for bit in kind.
  Crates (from that worktree's Cargo.lock): multishoot 7.2.0, multisolver 0.6.0, multidouble 7.3.0 (see ../../I1294-macm3 and the macm3 build notes).

## Settings

Checks (`--tilt --check_only --match valley --sigma 0 --threads 6`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); then `rule.py` (cmp-identical to W40's): go when stored is at most 1e-14 and control is above 1e-10; plain is information.
Main run: `--tilt --storage block --plan stored --match valley --sigma 9.03959 --threads 6 --tol 1e-15 --max_it 16 --newton 2 --compare --save nh30928125h22w_D3.009281_M320_newton.npz`, output `rii_m320_block` (JSON rows) and `rii_m320_block.log`.
sigma 9.03959 is t5's (hp's sigma_pred over the lowest M 320 readings; degrees 2 and 3 give 9.03959 to 9.03959).

## Stop rules (t5's m476) and how `chain.sh` applies them

- Newton gate: max abs F at most 1e-26 after step 2, else the run stops before the factor (`newton_gate.py`, cmp-identical to W40's `newton_gate_final.py`; its test logs in `gate_test/`, rerun here).
- A mode LU pivot range above 1e6 stops the run: read as the largest pivot above 1e6 (`pivot_gate.py`; tests `gate_test/p*.log`, `pivot_gate_test.log`; the log prints the pivots only after the factor, so it stops the run before its iterations). A ratio of largest to smallest above 1e6 would stop every earlier run (W5 4.8e7, W40 1.8e8).
- Floor: a Newton step that cuts max abs F by less than 10x with max|dz| at most 1e-12 is the floor and the run moves on. rii.py does not print dz, so `chain.sh` copies the state after step 1 to `step1_state.npz` and `dz_steps.py` reads max|dz| of each step from the input, step 1 and the final `--save` state.
- Sampler: `sampler.sh` writes CPU, load, memory and battery every 10 min to `sampler.txt`.

## Added measurement (t5's m477, 2026-12-17 17:02 UTC; no change to the run)

t5 confirmed the pivot reading: the largest mode-LU pivot above 1e6 stops the run (the guard against the out layout's largest pivot of 1.1e17; the ratio is not the test).
W52's own-plan residual in the walk's check (`planchk/W52_pt_own.log`) is 4.96e-20, above the 1e-20 gate the walk adopted at W65: W52 is the one kept walk row above it. The Newton steps re-solve W52 on a fresh plan, so they measure how far its stored Delta lies from a converged one. At the Newton gate: Delta before step 1 and after each step, dDelta per step, |F| and max|dz| per step (scale: the R5 replans of W65 and W66 moved Delta by 6e-23 and 7.8e-22).
The log prints dDelta (4 digits) but not Delta, so `delta_steps.py STATE0 STATE1 [STATE2]` reads Delta as the double-double zh[-1] + zl[-1] of the input, of `step1_state.npz` (copied by `chain.sh` 20 s after the `newton 1:` line) and of the final `--save` state, to 34 digits, with each step's dDelta as the exact difference. It stops with a MISMATCH when that difference disagrees with the state's own recorded dDelta (2e-31 + 1e-6 relative). `delta_steps_test.log`: W40's input and final state agree (1.8908e-29 against 1.89101e-29), and a copy of W40's final state with zl[-1] shifted by 1e-27 is reported as a MISMATCH (exit 1).

## Result (2026-12-18 08:35 UTC)

Main run 2026-12-17 16:59:29 to 2026-12-18 08:32 UTC, exit code 0, 55,980.51 s (15.55 h), `time -l`: user 324,883 s, sys 754 s, 5.82 cores, max resident set 3.760 GB, peak footprint 2.788 GB.

| | |
|---|---|
| lam | 9.0395940758333139599 |
| gamma = 1/lam | 0.11062443640842524368 |
| iterations to 1e-15 | 3 (233.7, 188.5, 183.4 s; corrections 1.093e-06, 3.374e-14, 5.135e-20) |
| max abs M(lam)x / max abs x | 5.231e-26 |
| lam - sigma 9.03959 | +4.076e-06 |
| factor | 42,483.3 s, pivots 2.222e-05 .. 9.969e+03 (largest below 1e6) |
| Newton | step 1 7.490e-20 -> 8.918e-28, dDelta -9.575e-23, 6281 s; step 2 8.918e-28 -> 3.699e-28, dDelta +8.036e-31, 6357 s |
| lam(after) - lam(before the Newton steps) | +2.939e-22 (gamma -3.597e-24), one iteration of 186.3 s |

The digits of gamma beyond the 20th move with the compare step (3.6e-24 in gamma); the quoted 20 digits are the log's.
Neighbors (`neighbors.py`, gamma of the other M 320 22-node walk points, read from their raw folders): a cubic through W43, W47, W61 and W66r predicts 0.11062443673124 at W52 (W52 minus it -3.228e-10); the same four-point cubic for W47 from W40, W43, W52, W61 misses by -3.407e-10. This is an interpolation spread, not an error bar.
Machine during the run: 93 samples every 10 min (`sampler.txt`): load average 3.4 to 48.5 (median 7.9); `suggestd` among top's first eight processes in 63 of 93 samples at 73% of a core on average when present; battery 67% to 47% on AC power.
Scoring of the forecast: `forecast.md`. Files: `score.py` (`score_out.txt`), `delta_steps.py`, `dz_steps.py`, `neighbors.py`.
