# I1203-mm5: γ at low D (3.05 to 3.3) on the τ-mapped grid: roots, grid CSV, and fits (step 4 stopped at P1)

Machine: mm5 (Mac mini M5 Pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203
Step 1 written 2026-12-05 15:35 UTC by the clock. Step 2 (criteria.md) follows it. No run has started. Code read: origin/main 0ba3e99b (worktree `choptuik-i1203`).
Raw records read at choptuik-large-d-raw c0dcbf6b2.

## Folder map (2026-12-06 00:50 UTC by the clock)

The sections below are step 1's (which γ at D 3.044375 is right); they were written first and not changed. Later work is in the folders:

| folder | what |
|---|---|
| `pilot/` | D 3.05: mapped states, matched and outward determinants, roots, checks |
| `followon/` | scripts and criteria of the follow-on; the grid CSV script `grid_csv.py` |
| `D3.3/`, `D3.2/`, `D3.1/`, `D3.075/`, `D3.0625/` | γ on M′ 96 and 128, D_m roots, accepted |
| `grid/` | `grid_gamma.csv`, 12 rows (D 3.05 to 3.3, one per D and M′) |
| `ecker/` | my γ against Ecker et al.'s published γ where one exists (none at D 3.075 and 3.0625); the grid CSV's columns |
| `desk_tilt/` | desk check of `mode_det` on the tilted re-noded states (D 3.030 to 3.033) |
| `fits/` | step 4, fits of γ(ε), ε = D − 3: stopped at P1 (planted truths failed), no fit of the real γ; rules in `criteria_fits.md` and `criteria_fits_amendment1.md` |
| `design/` | design study on planted data only (no solve, no fit of the real γ): which added γ points, D 3.04 to 3.02, make step 4's planted test pass. None does; rules in `design/criteria.md` and `design/criteria_amendment1.md` |

## Step 1 verdict

**0.157935 (`hp/data/gamma_tau_lowD.csv`, the root of the matched determinant D_m, #1078) is right. 0.194522 (#1072's closing
comment) is a sign flip of noise in the outward determinant D_out.** Status: numerical evidence. The two are different roots of
different determinants of the same state; #1094's sprite noted the mismatch (its finding 4), #1078 had found the cause.

| # | evidence | figure | source |
|---|---|---|---|
| 1 | D_out at D 3.044375 is not resolved: its double-double LU's pivot ratio | 3.2e-37 (floor about 1e-32) | `I1083-dh370/four_out.jsonl` |
| 2 | D_out at four rates 3e-13 apart gives signs +, +, −, + and ln\|det\| 3600.03, 3604.18, 3601.21, 3596.73 (a simple root gives one line) | no root there | same, `2b_four_match_out.log` |
| 3 | D_m at the same four rates: signs −, −, −, −, on one line | residual 6.1e-13 here (4.4e-13 by #1083's script), bar 1e-6; pivot ratio 5.2e-8, bar 1e-20 | `I1083-dh370/four.jsonl` |
| 4 | #1072's roots (λ 5.140803, 5.140867) lie where D_m is −1 and D_out is noise: D_m is −1 at the scan points λ 5.1 and 5.2 on either side | no sign change there | `I1072-dh370/gamma_D3.0444.jsonl`, `I1078-win2/scan_m96.jsonl` |
| 5 | Where D_out is resolved (D 3.15, pivot ratio 2.5e-7) D_m and D_out have the same root | γ differs from #1072's by +1.5e-14 (D_m), +4.7e-14 (D_out) | `I1083-dh370/root_D3.15_h0.001.jsonl`, `3_root_D3.15_h0.001.log` (D_out's pivots 3.85e-4 to 1.55e3) |
| 6 | D_m's root at D 3.044375: one sign change on a 37-point scan, λ 4.5 to 7.5 | λ 6.3317279956 (M′ 96), 6.3317291480 (128), 6.3317291637 (160); smallest pivot ratio on the scan 5.7e-12 | `I1078-win2/scan_m96.jsonl`, `4_root_m96_6.25_6.50.jsonl`, `root_m128.jsonl`, `I1078-dh370/m160_root/` |
| 7 | the M′ ladder, from D_m | −2.874e-8 (96 to 128), −3.918e-10 (128 to 160) | same |
| 8 | the root does not move with the plan: hmax 0.001 (1815 matched steps) against 0.05 (1266) at M′ 96 | the same double | `I1078-win2/root_m96_h0.001.jsonl` |
| 9 | planted root, D 3.044375 on the matched layout (control `--mutate=shift` fails) | recovered to 1.7e-13 (bar 1e-9) | `I1083-dh370/README.md` step 4 |

`python3 -I step1_check.py RAW c0dcbf6b2 CSV` reads rows 1 to 8 from the stored records (`step1_check.txt`, exit 0). Its three
controls fail as they must, each on the check it targets: `--mutate=fourout` (the outward record where the matched one belongs,
exit 1), `--mutate=shiftgamma` (γ(160) + 1e-9, exit 1) and `--mutate=scanflip` (the scan point at λ 5.1 given the other sign, so
the one-sign-change and the no-change-at-#1072's-λ checks both fire, exit 1). Rows 3, 5 and 9 are checks of #1083 that this folder reads, not reruns.

**Why #1072's checks passed it.** `accept_step3.py` asks for one sign change, |F| below 1e-27 and a count of determinants.
All three hold for a noise flip. Its three mutations break the root search, not the determinant's resolution, so none of them
could fail on this. A pivot-ratio gate on the determinant itself (bar 1e-20, #1083's) is the check that can: #1072's record
fails it (ratio 3.2e-37).

## The curve (information, no pass rule for the root)

`desk_gamma_3044.py` (`desk_gamma_3044.txt`), local exponent p = d ln γ / d ln(D − 3) between stored values:

| from D | to D | p |
|---|---|---|
| 4.0 | 3.7 | 0.1965 |
| 3.7 | 3.6 | 0.2235 |
| 3.6 | 3.5 | 0.2406 |
| 3.5 | 3.15 | 0.2900 |
| 3.15 | 3.1 (Ecker et al.'s 512-mode value) | 0.3095 |
| 3.1 | 3.044375, matched | 0.2941 |
| 3.1 | 3.044375, #1072's | 0.0377 |

- A quadratic in ln(D − 3) through D 3.5, 3.15, 3.1 predicts γ 0.15412. The same recipe predicting known points from the
  three nearest above misses by ln ratio −0.0001, −0.0251, −0.0153. The matched value is +0.0244 from the prediction (1.0 times
  the largest of those misses, opposite in sign to them), #1072's is +0.2328 (9.3 times).
- Carried to D 3.05 with its own exponent, the matched value gives 0.1636 and #1072's 0.1954. The repo's published value there,
  0.16 to two digits (`hp/data/published_lowD_limits.json`, Ecker et al.'s text, not read by me), puts the first inside by 0.7
  half-units and the second outside by 7.1.
- Controls: `--mutate=swap` runs the pass line on #1072's value and fails (exit 1). `--mutate=planted` replaces the data by a
  planted quadratic; the recipe returns it to 1e-12, its true value passes and a value 20% high fails (exit 0).
- This reads the curve, not the determinant. The recipe's three leave-out misses are three numbers, not an error bar.

## Discrepancies found (reported, not fixed)

1. **The matched plan's residual F_m is above win2's own criterion 1** ("|F| ≤ 1e-27 on both plans", #1078, 2026-11-24 17:40):
   M′ 96 1.05e-26, M′ 128 2.63e-27, M′ 160 2.44e-26 (10.5, 2.6, 24.4 times the bar). The table and `tau_reject` gate on F_out
   (1.8e-29, 3.5e-29, 8.0e-29). At D 3.15 F_m equals F_out. I found no post that calls this a miss. Its effect on λ is not
   tested here; a test is a Newton re-converge of the state on the matched layout and a second root.
2. **#1072's "no outside target" at D 3.044375 is not quite so:** the repo holds a published two-digit γ(3.05) ≈ 0.16.
3. **`lowD_gamma.py` finds D_out's root.** On `main` (0ba3e99b) `hp/mode_matched.py` and `mode_matched_bracket.py` exist (863a4ba4),
   `lowD_gamma.py` is unchanged, and `accept_step3.py` is only in raw (`I1072-dh370/`). The order's step 3 recipe would, at D below
   about 3.1, return a noise flip again. Where D_out stops being resolved between D 3.15 and 3.044375 is not measured.

## Files

- `step1_check.py`, `step1_check.txt`, `step1_check_mutate_fourout.txt`, `step1_check_mutate_shiftgamma.txt`
- `desk_gamma_3044.py`, `desk_gamma_3044.txt`, `desk_gamma_3044_mutate_swap.txt`, `desk_gamma_3044_mutate_planted.txt`
- Step 2: `criteria.md` (the predictions and the pilot's pass and stop rules, written before any run), `predict_lambda.py`, `predict_lambda.txt`,
  `predict_lambda_mutate_lowfamily.txt`, `predict_lambda_mutate_shiftdata.txt`, `predict_lambda_mutate_shiftheld.txt`
  (`~/venv-314/bin/python -I predict_lambda.py CODE RAW REV [--mutate=...]`, CODE a checkout of the code repo, RAW a clone of this repository)
