# REPORT: wave-map λ₁(d), 3 ≤ d < 7 (agent-comms issue 25)

Run on the sprite, 2026-12-11 05:33–06:30 UTC. No subagents. Nothing committed, pushed or posted. The task text is not
quoted in any repository file. Raw output: `~/outac25/` (492 KB; its README.md names every folder).

## Result

`wavemap_ss.py` now takes d. The threshold profile f₁ and its unstable mode λ₁ were computed at 24 values of d in
[3, 6.9921875], each at 60 digits (210 series terms) and 80 digits (280 terms). The two precisions agree on λ₁, f₁′(0),
f₁′(1), f₁(1) to the 55 printed digits of the shorter run (largest differences over the 24 d: λ₁ 4.7×10⁻⁵⁵, f₁′(0)
4.0×10⁻⁵⁴, f₁′(1) 3.6×10⁻⁵⁶, f₁(1) 4.9×10⁻⁵⁵). Selected rows at 80 digits (`~/outac25/make_tables.py run80` prints all):

| d | f₁′(0) | f₁′(1) | f₁(1) | λ₁ | λ₁ − (d−3)/2 |
|---|---|---|---|---|---|
| 3 | 21.75741418 | −0.30566441 | 1.57079633 | 6.33362532562 | 6.3336 |
| 3.5 | 14.47032326 | −0.18771055 | 1.6083738 | 4.86908976633 | 4.6191 |
| 4 | 10.99529915 | −0.10653521 | 1.60633799 | 3.99883171727 | 3.4988 |
| 4.5 | 9.027989097 | −0.046214157 | 1.59060758 | 3.41804268795 | 2.668 |
| 5 | 7.821192701 | 0 | 1.57079633 | 3 | 2 |
| 5.5 | 7.080709513 | 0.034969359 | 1.55136401 | 2.68140837883 | 1.4314 |
| 6 | 6.715075334 | 0.059052163 | 1.53533531 | 2.4262392952 | 0.92624 |
| 6.5 | 6.884573646 | 0.0685232 | 1.52713519 | 2.21025885192 | 0.46026 |
| 6.75 | 7.570880208 | 0.062156528 | 1.53021492 | 2.109319257 | 0.23432 |
| 6.875 | 8.619176277 | 0.05124042 | 1.53697367 | 2.05792265114 | 0.12042 |
| 6.9375 | 10.00142393 | 0.040154855 | 1.54415471 | 2.03081869768 | 0.062069 |
| 6.96875 | 11.73447126 | 0.030512826 | 1.55050212 | 2.01635492445 | 0.03198 |
| 6.984375 | 13.85884436 | 0.022724227 | 1.55566431 | 2.00863112589 | 0.016444 |
| 6.9921875 | 16.43253308 | 0.016693616 | 1.55967359 | 2.00452519583 | 0.0084314 |

Also computed (in `run60/`, `run80/`): d = 3.1, 3.25, 3.75, 4.25, 4.75, 5.25, 5.75, 6.1, 6.125, 6.25.

- **λ₁(5) = 3** to better than 10⁻⁷⁵ at 80 digits, with f₁′(1) = 1.07×10⁻⁸¹ (so 0) and f₁(1) = π/2 to 3×10⁻⁷⁵.
- **The branch ends at d = 7.** λ₁ decreases monotonically from 6.3336 and meets the cone series' pole (d−3)/2 at d = 7
  (λ₁ − (d−3)/2 is within 8% of 7−d over the last six d); f₁′(0) grows from 7.57 (d = 6.75) to 16.4 (d = 6.9921875).
  This is consistent with BBM17's conjecture and with matter/SIGMA.md §5 (flat f₁ ends at d = 7, λ → 2). Numerical
  evidence up to d = 6.99 only. The solver does not go to d = 7 (next resonance, k = 2, not implemented).
- **One unstable mode** (winding of W times the pole factor in Re λ ∈ [0.25, 14], |Im λ| ≤ 7, 30 digits): 2 for f₁
  (gauge + λ₁) at d = 3, 4, 4.5, 5, 6, 6.5, 6.875, 6.9375; 1 for the explicit f₀ at d = 3, 4, 4.5, 5, 6.

## Files changed (worktree ~/wac25 at main 20152ec2; nothing staged)

```
 M notes/HARMONY.md                                 (+57: one new block after the pilots' controls paragraph)
 M solver/harmony/magnetism/wavemap_ss.py           (d as an argument; resonant d = 5 branch; find_lambda; check_d; docstring)
?? solver/harmony/magnetism/wavemap_scan.py         (scan / compare / published)
?? solver/harmony/magnetism/wavemap_ode_check.py    (independent double-precision shooting, scipy)
```

`git status --short` at the end shows exactly these four lines. No tracked file was deleted or truncated. One scratch output of mine outside the repository, `scan30/seed30_a.jsonl` (the d = 3 line and five error lines of my
first scan attempt, before the pole-free root search), was removed with `rm -f` on its literal path; I should have moved
it aside. Its d = 3 line is reproduced in `scan30/partial_3_to_4.jsonl`; the rest were errors. The HARMONY.md block
cites the raw folder as `harmony-sprite/magnetism/`; that name is my guess, so rename it in the text if t5 pushes the
output elsewhere. `python3 wrap_prose.py notes/HARMONY.md` exits 0. `python3 check_numbers.py --selftest` exits 0
(`controls/check_numbers_selftest.log`, 4 m 20 s; "30 of 30 input mutations rejected").

## What changed in the solver

- `D` is set by `configure(d, dps, n, mutate, rm)` (d read exactly from its decimal string); nothing sets the precision
  at import (the pilot script did, and #1266 moved the others to main).
- Data at r = 1: the equation there gives (d−3) f′(1) = (d−1) sin 2f(1)/2. One parameter, b = f′(1), fixes f(1) =
  π/2 − asin(2(d−3)b/(d−1))/2 on the branch that holds f₀ and f₁. At d = 3 this is f(1) = π/2 with b free, as before.
- At d = 5 (2k = d−3, k = 1) the series in x = 1−r is resonant at x²: g₂ is free and the equation there is a solvability
  condition on f(1). That d is solved with (f′(0), f(1), g₂) as unknowns and the solvability condition as the third
  equation. Nothing else in [3, 7) is resonant.
- λ: the cone series has poles at λ = (d−3)/2 − k; `pole_factor` multiplies them out for the winding count and for the
  root search (so a pole is never taken for a root). `find_lambda` tries the secant from the seed, else brackets a sign
  change and uses Illinois.
- Output at d = 3 is unchanged: `compare_pilot.py`/`compare_orig.py` below. After the last edit (removing the import-time
  `configure()`), `wavemap_ss.py 60 170` was rerun: its f₁ strings (a, b, c, g₂, λ₁) equal `acc/out_wavemap_60_170.txt` (`acc/post_edit_60_170.txt`).

## Acceptance criteria

Commands run from `~/wac25` with `source ~/venv/bin/activate`, each under `nice -n 10`. Checks are re-run with their exit
codes in `controls/final_checks.log`.

| # | criterion | command | exit | deciding lines |
|---|---|---|---|---|
| A1 | d = 3 reproduces the pilot's λ₁, 60 against 80 digits | `python solver/harmony/magnetism/wavemap_ss.py 60 170` and `... 80 240` (logs `acc/out_wavemap_60_170.txt`, `_80_240.txt`); then `python ~/outac25/acc/compare_pilot.py` | 0, 0; 0 | `\|lam60 - pilot\| = 4.38e-48  \|lam80 - pilot\| = 4.36e-48 (pilot truncated at 47 decimals)`; `\|lam60 - lam80\| = 1.91e-50  \|a60 - a80\| = 5.43e-50 (pilot reports 3e-51)`; `ACCEPTANCE d = 3: pass` |
| A1b | the unmodified script gives the same strings | `python ~/outac25/orig/wavemap_ss_orig.py 60 170` (and 80 240), then `python ~/outac25/acc/compare_orig.py` | 0, 0; 0 | `60/170 strings identical: True`, `80/240 strings identical: True` (f₁ a, b, λ₁; f₀ a, b) |
| A2 | the explicit wave map is recovered as the planted solution at every d, two precisions agree | `python solver/harmony/magnetism/wavemap_scan.py scan 80 280 run80/w80_{A,B,C,D}.jsonl <6 d each> --seed=scan30/seed30_all2.jsonl`, `scan 60 210 run60/w60_{AB,CD}.jsonl <12 d each> --seed=...` (logs in the folders) | 0 ×6 | `grep "^exit" run80/*.log run60/*.log`: six `exit 0` |
| A2a | planted f₀ | `python ~/outac25/controls/summarize.py` | 0 | `run60: 24 f0 records, control_f0 true in 24 ... max \|a-exact\| 4.33e-55, max \|b-exact\| 4.9e-56 (d = 5 only: \|c-exact\| 3.42e-55, \|g2-exact\| 6.98e-57); pass level 1.0e-30`; `run80: ... control_f0 true in 24 ... max \|a-exact\| 4.84e-75 ... \|c-exact\| 2.07e-75, \|g2-exact\| 4.0e-76; pass level 1.0e-40` |
| A2b | two precisions agree (threshold 1e-50 on λ₁, f₁′(0), f₁′(1), f₁(1)) | `python solver/harmony/magnetism/wavemap_scan.py compare run60/all60.jsonl run80/all80.jsonl --thresh=1e-50` (`run80/compare_60_vs_80.txt`) | 0 | 24 rows `ok`; e.g. `3.0 6.3336253 4.65e-55 3.97e-54 1.6e-56 4.87e-55 [True, True, True, True] ok`, `6.9921875 2.0045252 2.81e-55 3.46e-54 1.6e-57 3.9e-55 ... ok`, `5.0 3.0 0.0 ...` |
| A3 | the subagent's approval | none used | n/a | I ran as the sprite agent approved on 2026-12-11; no subagent was spawned |
| F1 | first step: SIGMA.md rows and λ₁(5) = 3 before any new value | `python solver/harmony/magnetism/wavemap_scan.py published run80/all80.jsonl` (d = 4, 5, 6 single 30-digit runs were compared with SIGMA.md's table first, by eye; the script's first run was on the 30-digit seeds `scan30/seed30_all2.jsonl` while the 80-digit chunks ran, before their output was read) | 0 (after KNOWN_NO; the first run exited 1 on two rows) | 32 of the 35 rows are within half a unit of the last quoted digit; the other three are in KNOWN_NO: `3 a 21.757413 BCT00 1.18e-6 NO (known)`, `5 a 7.821194 sigma_css 1.3e-6 NO (known)`, `5 lambda1 3.0000002 sigma_css 2.0e-7 NO (known)`; `5 lambda1 3 BBM17 0.0 yes` |

## Controls (each can fail)

| control | command | exit | deciding lines |
|---|---|---|---|
| f₀ planted, mutated profile (coefficient × 1.01) | `~/outac25/controls/run_mutations.sh` (`controls/mutations.log`), d = 3, 3.5, 4, 5, 6, 6.5 | 1 at each | `"control_f0": false`, e.g. d = 4: `"\|a-exact\|": "0.012", "\|b-exact\|": "0.0128"` |
| λ₁(5) = 3 can fail | same script, last step (mutated f₁ at d = 5) | 1 | `2.960016638944505909053758 abs(lam-3) = 0.04` |
| published-row check can fail | `wavemap_scan.py published scan30/mutated_d4.jsonl` (mutated d = 4) | 1 | all 8 d = 4 rows `NO`, e.g. `4 lambda1 3.9988317 sigma_css 0.0598 NO` |
| two-precision check can fail | `wavemap_scan.py compare controls/shortN_80_150_d4.5.jsonl controls/ref80_d4.5.jsonl --thresh=1e-50` (80 digits with 150 terms against the sweep) | 1 | `4.5 3.4180427 2.08e-44 4.18e-47 2.91e-47 1.25e-47 ... FAIL` |
| gauge λ = 1 (time translation), every d, both precisions | in every record (`gauge_left`, `W(1)`); `summarize.py` | 0 | `left solution vs r f'/f'(0): max over f0 4.74e-61, over f1 3.83e-60` (60 digits), `3.8e-81`, `3.75e-80` (80); `W(1) (d != 5): max f0 3.57e-56, f1 3.67e-59` / `2.84e-76`, `3.65e-79`; `control_gauge true in 24` both |
| profile at a second matching point (r = 0.6) | in every f₁ record | 0 | `max f1 3.51e-60` (60), `2.81e-80` (80); d = 5 solvability residual `3.11e-61`, `4.22e-81` |
| matching point r = 0.45, 0.5, 0.55 at d = 4.5 (40 digits, 150 terms) | `wavemap_scan.py scan 40 150 controls/rm_<r>.jsonl 4.5 --only=f1 --rm=<r> --seed=...` | 0, 0, 0 | all three print λ₁ = 3.418042687945209740388511174599691 (35 printed digits; 6, 7, 7 nodes) |
| independent method (scipy DOP853 shooting, shares only the equations) | `python ~/outac25/controls/run_scipy_check.py 3.25 3.5 4 4.5 5.5 6` (`controls/scipy_check.log`), starts perturbed by 0.1% (f₁′(0)), 2% (f₁′(1)), 0.05 (λ) | 0 | `\|dlam\|` 6.58e-13 (3.25), 1.12e-12 (3.5), 9.67e-12 (4), 3.44e-11 (4.5), 1.04e-7 (5.5), 7.07e-7 (6); the same code with the profile coefficient × 1.01 moves λ₁ by 0.03–0.1 |
| published rows, independent codes | `published` (A F1 above) | 0 | BCT00 and BBM17 at d = 3, 4, 5, 6; `matter/SIGMA.md` §5's flat-space table (its own DOP853 shooting) at d = 6.125, 6.25, 6.5, 6.75, 6.875: all `yes` to the quoted digits |
| mode count | `controls/run_winding.sh`, `run_winding2.sh`, `run_winding_f0.sh` (`wavemap_ss.py 30 80 --d=<d> --wind`) | 0 each | f₁: `"winding_box_Re[0.25,14]_Im[-7,7]": "2.0"`, expected 2, at d = 3, 4, 4.5, 5, 6, 6.5, 6.875, 6.9375; f₀: `"1.0"`, expected 1, at d = 3, 4, 4.5, 5, 6 |
| the resonant d = 5 solve against the neighbours | `wavemap_scan.py scan 30 80 controls/d5_pm.jsonl 4.999,5.001` | 0 | mean a = 7.8211936043, mean λ₁ = 3.0000001947 (matter/SIGMA.md's 7.821194 and 3.0000002) |
| documented command as written | `python3 solver/harmony/magnetism/wavemap_ss.py 80 280 --d=4.5` (`repro/doc_cmd_d4.5.log`) | 0 | f₀ and f₁ strings equal the sweep's d = 4.5 row to the last digit (difference 0.0) |
| unseeded scan over a d list | `wavemap_scan.py scan 30 80 repro/seed_unseeded.jsonl 3,3.5,4,4.5,5,5.5,6,6.5,6.75,6.875,6.9375,6.96875,6.984375,6.9921875 --only=f1` (2 m 13 s) | 0 | 14 lines `# d = ... ok` |
| import side effect | `python3 -c "import wavemap_ss, wavemap_scan"` leaves `mp.mp.dps` unchanged; `python3 hp/import_precision.py` | (A) pass | (B), (C) fail for a missing `hpkernel` build, as on any machine without it; unrelated to this change |

Runs stayed under 20 minutes: the 80-digit chunks took 6 m 38 s to 8 m 25 s, the 60-digit chunks 7 m 1 s and 7 m 28 s. The
hardest case (d = 6.984375) ran first as a pilot at both precisions (`pilot/`: 48.8 s at 60/210, 96.8 s at 80/280, agreeing
to 4.5×10⁻⁵⁵ in λ₁). Process count never exceeded 4.

## What each ± or difference is

- **No ± on the tabulated numbers.** They are two precisions agreeing, not an enclosure. The quoted differences
  (4.7×10⁻⁵⁵ etc.) are between a 60-digit run with 210 terms and an 80-digit run with 280 terms; they equal the last
  printed digit of the 60-digit file (it prints 55 digits), so the true agreement is probably better. The series length
  sets the accuracy: with 150 terms at 80 digits λ₁(4.5) is off by 2×10⁻⁴⁴ (control above), about 30 × 0.5¹⁵⁰.
- A difference to a published number is `|ours − quoted|` against half a unit of the last quoted digit (a rounding
  bound). A difference to the scipy code (1×10⁻¹² to 3×10⁻¹¹ at d ≤ 4.5, 10⁻⁷–10⁻⁶ at d = 5.5, 6) is the distance between two
  methods; the scipy code's own error at d ≥ 5.5 is set by its start series at r = 1 (at d = 6 its f₁′(0) was off by 9×10⁻³
  with the start 10⁻⁵ from r = 1 and by 10⁻⁶ with it 10⁻⁶ from r = 1).
- The matching-point test is equality of 35 printed digits, not a bound.
- The winding counts are at 30 digits, on a coarse contour (240 points, step phase below 1 rad): numerical evidence, not
  a proof of "one unstable mode".

## Disagreements with the premise

1. **f(1) is not an extra unknown for d > 3.** One parameter, f′(1), fixes f(1) at every non-resonant d (the unknowns stay
   two, as at d = 3). Only d = 5 needs f(1) as an unknown, together with the free g₂ and the solvability equation.
2. **The pilot's "60 vs 80 digits, 3e-51" does not reproduce.** The same script at the pilot's settings (60/170 against
   80/240) gives 1.9×10⁻⁵⁰ in λ₁ and 5.4×10⁻⁵⁰ in f₁′(0); the unmodified script gives identical strings, so this is the
   script's behavior (limited by 0.5¹⁷⁰ ≈ 7×10⁻⁵² times an amplification of about 30), not my edit. The 47 printed decimals
   of the pilot's λ₁ and the pilot's f₁′(0) are reproduced (|diff| 4.4×10⁻⁴⁸ is the pilot string's truncation). The
   pilot's raw files `harmony-mac/magnetism/out_wavemap_*.txt` are not in this machine's clone of the raw-data repository
   (no `harmony-mac/` folder, and I have no network), so the comparison is to the 47-decimal string in notes/HARMONY.md.
3. **matter/SIGMA.md's d = 5 row is not an exact solve.** Its 7.821194 and 3.0000002 are the mean of D = 6 ± 10⁻³ (as its
   §3 says). This solver's mean at d = 4.999 and 5.001 gives 7.8211936 and 3.00000019; the exact d = 5 solve gives
   7.8211927011 and λ₁ = 3. The SIGMA row's D = d + 1, so "SIGMA.md:194-197" holds d = 3 to 6 (D = 4 to 7).
4. **[BCT00]'s f₁′(0) = 21.757413** against our …414: already listed in notes/HARMONY.md; the quoted digits of BBM17 and
   SIGMA.md agree with ours.
5. **λ₁ → 2 and f₁′(0) → ∞ as d → 7**: the requested range is exactly the f₁ branch's range (BBM17's conjecture, SIGMA.md
   §5). A fit exponent for f₁′(0) against 7−d drifts (4.3, 4.2, 4.1 over the last three halvings, d* = 7 assumed), against
   SIGMA.md's 4.5; I did not pursue it.
6. **The first `published` run at 30 digits exited 1** on two rows, BCT00's f₁′(0) and SIGMA's d = 5 λ₁ (items 3 and 4); I
   then added SIGMA's d = 5 f₁′(0) row, put the three in KNOWN_NO with their explanation after checking item 3
   numerically (d = 4.999 and 5.001), and kept the mutated-d = 4 control that fails.

## Not done / limits

- No enclosure and no proof: the mode count is a winding at 30 digits at 8 values of d (f₁) and 5 (f₀); the 3–5 day
  certification in notes/HARMONY.md is untouched.
- d = 7 and beyond are not implemented. The scipy check is at d ≤ 6.
- `wavemap_ode_check.py` start series are short; its d ≥ 5.5 results are accurate only to 10⁻⁷–10⁻⁶.
- I did not run the sweep with the same d list twice (the documented unseeded 30-digit scan and the single d = 4.5
  80-digit command both reproduce the sweep's numbers; the full sweep itself is one run).

## For t5

- Push `~/outac25/` (the README.md there names each folder). `orig/` holds a copy of the tracked script as of 20152ec2 and
  can be left out; `scan30/seed30_extra_with_failures.jsonl` and `scan30/seed30_near7.jsonl` hold two failed seed attempts
  (they led to the pole-free root search and are kept as logs).
- Check the raw-folder name in the new HARMONY.md block (`harmony-sprite/magnetism/`).
- The new `wavemap_scan.py` is a driver around `wavemap_ss.py`; `hp/import_precision.py` (A) passes with it.
