# I1203-mm5/pilot: the D 3.05 pilot of the low-D γ ladder (mapped states, matched and outward determinants, roots, checks)

Machine: mm5 (Mac mini M5 Pro, 18 cores, 48 GB, NEON). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203
Rules: `../criteria.md` (written before any run, raw 5f9c3b368). Code: origin/main 0ba3e99b (worktree `choptuik-i1203`), interpreter `~/venv-i1157` (hp build of main 8fd4c93b, multidouble 6.4.0).
Live folder, updated at each step; written by the clock, first line of the run 2026-12-05 15:47 UTC. The state of the run is the last section.

## Step 0: environment (15:48 to 17:57 UTC, the planted pair last)

- `step0/selftests.log` (`run_selftests.sh`): every exit is the stated one. `tau_map_gain.py selftest` 0, `--mutate gp` 1 (also lo, parity, dps40,
  inverse, phase_gp, lenient, unbound, each 1); `mode_matched.py toy` 0, `--mutate=shift` 1; `mode_matched_bracket.py selftest` 0, `--mutate=shift` 1;
  `raw_out.py --selftest` 0, `--mutate=accept_any` 1.
- The matched layout exists in this kernel build: at the stored D 3.044375 M' 96 state (raw `I1072-dh370/states3/tmap_tmap_tmap_lowDhm_x0.000157-0.975_D3.0444_M384_L0.4_M160_s1.9635_L0.4_M128_s1.9635_L0.4_M96_s1.9635.npz`),
  match node 6 (x 0.01), outward plan 1269 steps (|F| 1.77e-29), matched plan 1266 steps (|F| 1.05e-26): win2's numbers to the digit.
- `step0/xcheck_compare.txt` (`xcheck_compare.py`): D_m at λ 6.3 and 6.4 on that state against win2's scan (`I1078-win2/scan_m96.jsonl`): signs −1, +1;
  ln|det| 789.3638488483039 and 806.3246997569106, **the same doubles as win2's**, difference 0 (bar 1e-6). `--mutate=shift` (+1e-5 in ln|det|) exits 1. 418 and 421 s a determinant at 6 threads beside a second job.
- `planted_m96.log` (`run_planted.sh`, same D 3.044375 M' 96 state, planted at λ* = 5.0): the root is recovered to 1.65e-13 (bar 1e-9), exit 0; `--mutate=shift` (the planted zero put 1e-6 off) misses by 1.0e-6, exit 1, as it must.
  The planted runs' last evaluations lie within 2e-13 of an exact zero and have pivot ratios down to 1.9e-22, below the 1e-20 bar: the gate is a bar for the real records (`accept_step3m.py` reads only those), not for a planted zero.
- `accept_step3m.py` (the amended accept_step3, written before step 2 ran; its docstring lists the six checks): `accept/selftest*.txt`, seven runs on planted records
  (clean 0; `--mutate=d1072`, `secondflip`, `rootout`, `gamma`, `fout`, `dout` each 1, each firing the check it is named for), and `accept/win2_D3.0444_m96*.txt` on
  win2's stored D 3.044375 M' 96 records (0 on the real records; `d1072`, `secondflip`, `rootout`, `gamma`, `fout` each 1 on them). The `d1072` control feeds #1072's outward
  record (`I1083-dh370/four_out.jsonl`, pivot ratio 3.22e-37) as a D_m evaluation: check 2 fails, as t5 required.

## Step 1: the mapped D 3.05 states (15:50 to 16:07 UTC, `step1/step1.log`, `step1/solve.jsonl`, `states/`)

Source: the uniform M 384 state `hp/data/lowD_states/lowDhm_x0.000157-0.975_D3.0500_M384.npz` (Delta 2.484927163788103, M 256/320/384 differences -1.17e-9, -2.10e-11). s0 = 1.9634954084936205 (what `resolve_s0` picks for L 0.4).
Chain at L 0.4, each solve from the previous state, 6 threads (stop rule S1 not hit: 17 min of the 4 h):

| M' | Delta | converged | plan steps start / pass 1 / own | s |
|---|---|---|---|---|
| 160 | 2.4849271637930292 | True | 1947 / 1108 / 977 | 588.4 |
| 128 | 2.4849271641357955 | True | 1764 / 1050 / 869 | 264.5 |
| 96 | 2.484927174130655 | True | 1442 / 799 / 737 | 157.1 |

|F| of the last call 5.44e-29 at M' 96 (tolerance 1e-28). The outward plan of the M' 96 state at hmax 0.05 has 823 steps, |F| 8.09e-30 (S2 holds: below 1e-27); the matched plan 820 steps, |F| 4.64e-29 (F_m is below win2's 1e-27 bar here, 21 times; it was 10.5 times above it at D 3.044375).

## Step 2, scan A at M' 96 (16:08 to 16:23 UTC, `step2/scanA_m96.jsonl`)

| determinant | λ | sign | ln\|det\| | pivot min | pivot max | ratio | s |
|---|---|---|---|---|---|---|---|
| m | 5.9375 | -1 | 716.677350094 | 1.23e-04 | 1.22e+02 | 1.0e-06 | 436.3 |
| m | 6.1183 | -1 | 742.243663491 | 1.24e-04 | 1.32e+02 | 9.4e-07 | 437.7 |
| m | 6.3046 | +1 | 775.262832401 | 1.24e-04 | 1.43e+02 | 8.6e-07 | 437.6 |
| out | 5.9375 | -1 | 3891.843670548 | 1.23e-04 | 4.91e+17 | 2.5e-22 | 442.0 |
| out | 6.1183 | -1 | 4020.528214627 | 1.24e-04 | 2.12e+18 | 5.8e-23 | 441.8 |
| out | 6.3046 | +1 | 4159.783935682 | 1.24e-04 | 9.60e+18 | 1.3e-23 | 440.2 |

D_m: signs −, −, + with pivot ratios 1e-6 to 1e-8, the root between λ 6.1183 and 6.3046 (inside the predicted band [5.9375, 6.3046]). **D_out's pivot ratios, 1.3e-23 to 2.5e-22, fail the 1e-20 gate**: D_out is not resolved at D 3.05, so it is not used (no `root --both` run for it; check 5 is not applicable). Its signs −, −, + happen to be those of D_m.

## Step 2, roots at M' 96 (16:08 to 17:09 UTC)

Scan B (`step2/scanB_m96.jsonl`, λ 4.9, 5.4, 5.7, 6.9, 7.4, 7.95) puts the D_m sign at −, −, −, +, +, + on the ends of [0.8, 1.3] × 6.1183 (4.894 to 7.954): one sign change over 17 evaluations (S4 not
triggered, no widening). The bracket root (`step2/root_m96.jsonl`, xtol 1e-11, seeded from scan A, 8 new evaluations in 2780 s) lies at **λ 6.125169893224386, γ 0.16326077764899094**,
smallest D_m pivot ratio 1.46e-11, one sign change, inside the bracket's last interval (width 5.0e-12).

## Step 3, root at M' 128 (17:09 to 18:11 UTC)

`step3/root_m128.jsonl`: bracket [6.12417, 6.12617] (λ(M' 96) ± 1e-3), sign −1 and +1 at the ends, 6 evaluations in 3687 s (528 to 673 s each, beside one or two other jobs),
**λ 6.125170139637507, γ 0.16326077108107578**, smallest pivot ratio 5.2e-15. γ(M' 128) − γ(M' 96) = −6.568e-9 (λ +2.464e-7): a resolution change from one method, not a bound (S7 bar 1e-6;
−2.874e-8 at D 3.044375).

## Step 4, acceptance and the prediction (`run_accept_pilot.sh`, `accept_pilot*.txt`, `pilot_report.py`, `pilot_report.txt`)

- `accept_step3m.py check` on both groups: all six checks hold in each (`accept_pilot.txt`, exit 0). Check 5 is "not used" at M' 96 (D_out's smallest ratio 1.3e-23) and "not run" at M' 128
  (no D_out evaluation there, since it already failed the gate at M' 96).
- Controls on these real records (`accept_pilot_mutate_*.txt`): `d1072` (#1072's D_out record as a D_m evaluation, pivot ratio 3.2e-37) exit 1 with check 2 failing in both groups; `secondflip`, `rootout`, `gamma`, `fout` each exit 1.
  `accept/run_accept_controls.sh` (selftest and win2's D 3.044375 records) reports every control fired, and a bad input path reports NOT FIRED (a missing file also exits 1, so the script now asks for a FAIL line and no traceback).
- F_m (logged, not a rule): 4.64e-29 at M' 96, **3.14e-27 at M' 128 (3.1 times win2's 1e-27 bar)**. F_out: 8.09e-30, 5.01e-29 (S2 holds).
- Prediction (`pilot_report.txt`, predictions from `../predict_lambda.txt`, written before the run): M' 96 λ against the cubic (primary) 6.1183: ln miss +0.0011, inside the band [5.9375, 6.3046] (S5 holds).
  Against the other families: quad +0.0093, power +0.0074, offset +0.0140. The measured λ lies **above the whole spread of the four families** ([6.0399, 6.1183]), by 0.0011 in ln over the top one.
  γ(3.05) M' 128 0.163261 against the published two-digit 0.16 ± 0.005: 0.65 half-units, inside. Local exponent between D 3.044375 and 3.05 (both M' 128): 0.2779.
  `--mutate=shiftroot` (λ × 1.05) fails the band check (exit 1).
- Stop rules S0 to S8: none triggered (S6 does not apply, D_out is not resolved). Wall 2 h 24 min of the 12 h bar.

## State of the run

Pilot done 2026-12-05 18:12 UTC. Nothing is running. The other D (3.3, 3.2, 3.1, 3.075) wait for t5's reply.
