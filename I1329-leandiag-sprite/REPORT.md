# leandiag report (#1329, rows 91 to 93)

Branch `wip/i1329-lean-diag` (base `merge/lean-strip`, commits `lean: ...`, no push). 11 new files `lean/DSS/StripDiag*.lean` (3040 lines, 116 theorems, namespace `DSS.Strip`), `review/{Axioms_leandiag,MustFail_leandiag,MustFail_leandiag_2,MustFail_leandiag_3}.lean`, `review/gen_leandiag.py`, `review/check_leandiag.py`, one import line `import DSS.StripDiagStep3` in `lean/DSS.lean`. Text for FORMAL.md, README and its check list: `~/outleandiag/rows.md`. No `sorry`, no new axiom, no `native_decide`; no hypothesis stands in for anything.

## What is proved (statements in the files' docstrings)
1. **Path independence by Cauchy-Riemann** (`StripDiagCR`, `StripDiagInt`). `diag_hasDerivAt`: for G holomorphic on open V, continuous and integrable on the line Im = R, Hd(w) = int_y^R G(s + sigma c) c dsigma + int_{s+R}^oo G(sigma + iR) dsigma (c = 1 + i, s = Re w - Im w) has HasDerivAt (-G w) at every w whose ray to the line lies in V (`Hd_dir_c`: -cG, fundamental theorem; `Hd_dir_one`: -G, differentiation under the integral + fundamental theorem along the ray + derivative of the tail). `cd_of_partials`: continuous derivative D along 1 and 1 + i near w0 gives HasDerivAt f (D w0) w0 (mean value theorem along two segments; no HasFDerivAt).
2. **Across the line** (`StripDiagGlue`). `glue_horizontal`: continuous on open U, holomorphic off Im = y0, hence holomorphic on U. `boundary_ode` (`StripDiagBdry`): f continuous on a closed slab, f' = Phi inside, Phi continuous: t -> f(t + i y0) has derivative Phi on the boundary line.
3. **The operator on all of Omega_1** (`StripDiagOp`, `StripDiagHolo`). Phase g(t) = c e^(-it) (t <= tau), e^(-i tau) after, tau = max 0 (min (R - Im w) (-R - Re w)) (continuous on the plane), so leanwhole's `T_ball`, `T_lip` apply: `TopD_bound` (17/64 sqrt 2), `TopD_lip` (15/64 sqrt 2), `TopD_continuous`, `diag_fixed` (fixed point in the ball |e| <= 1/2, unique, limit of the iterates) on `OmD R m l` (Omega_1 in the strip -m <= Im <= l). `TopD_eq_Hd`: on the diagonal part TopD u = -e^w Hd. `TopD_holo`, `diag_main`: e holomorphic in the open core, `diag_ode`: e' = e + b(a, e) there, `diag_real`: real on a line where a_i are real and the path stays on it. `diag_unique` (`StripDiagUniq`): the only continuous e', |e'| <= 1/2, with that ODE in the core. `diag_decay` (`StripDiagDecay`): |e(w)| <= 200 / min(|w|, D0) for Re w <= -2R, |Im w| <= |Re w|, when |a_i(s)| <= 4/min(-Re s, D0) for Re s <= -R.
4. **Instances** (`StripDiagInst`, `StripDiagInst1`). Omega_c by conjugation to `OmD R (L pi) (M pi)`: inverse `ZcR` (Zst for Re <= -R, Zlo else), `ZcR_continuousOn`, `ZcR_ai_bound` (|a_i| <= 1/32 on all of Omega_c), `aC_*`, `cone_solution_data`. Omega_1 itself with `Z1R` (Zst / Zup): `Z1R_ai_bound`, `f1_solution_data` (existence, unique, ODE, real on the top line, decay, uniqueness).
5. **Step 3 closed** (`StripDiagStep3`). `cone_solution`: for M, L > 0, 128 <= R <= L, M there is E (= f_c): continuous on Omega_c, |E| <= 1/2, holomorphic in the open core, E' = E + b(a(zeta(w)), E) there and on the top line (boundary ODE), real on the bottom line, the decay above (C = 200, d = min(|w|, (M+L) pi/2)), and the only bounded solution. `step3_closed`: with X = L pi + 4R, w_t = -X + i L pi, for rho <= coneRadius M L (X + 1): E o omega on the upper half disc B(-kappa, rho) extends to a function holomorphic on the disc exactly if E(w_t) is real (real values spread along the top line by `real_of_ode` in the variable omega, K = 79/64 uniform: `top_real_spread`, `phi_lip`). `step3_difference`: f_1 of `step2_upper` is real there, so E(w_t) real iff (E - f_1)(w_t) real. `cone_agrees_lower`: on Wlo, E is `step2_lower`'s solution.

## Checks (exit codes)
| check | result |
|---|---|
| 11 modules built one by one (`lean -DwarningAsError=true -DautoImplicit=false`, outputs in `~/outleandiag/oleans`, not `lake build`, to leave the shared `.lake` alone; `~/outleandiag/out/build_mods.log`) | all exit 0 |
| `lean review/Axioms_leandiag.lean` (116 theorems) | exit 0, 116 lists, all `[propext, Classical.choice, Quot.sound]`; `ci_review.check_axioms`: pass |
| `lean review/MustFail_leandiag{,_2,_3}.lean` | exit 1, with 19, 46, 51 errors, none for an unknown name; `ci_review.check_mustfail`: pass (each file) |
| `python3 ~/covstatic.py ~/wleandiag <11 modules> leandiag` | the four lists are empty (116 theorems, 116 breaks) |
| `~/venv/bin/python review/check_leandiag.py` (grid iteration from 0 at h = 0.5 and 0.25: contraction ratio 0.094 <= 0.3315, fixed point, real on the line, Cauchy-Riemann and ODE residuals 1.9e-3 -> 6.3e-4 and 2.3e-3 -> 5.7e-4, path independence 4.1e-3 -> 1.0e-3, uniqueness from another start, decay constants; shares only the statements) | exit 0 |
| `--mutate=phase / direction / tau / cr / real / contract / alt / decay / ode` | each exit 1 |
Not run: `lake build DSS.StripDiag...` (the modules were built with `lean` directly, same options as the lakefile) and the CI script `ci_review.py` as a whole (its pieces were applied to the three outputs).
Breaks: one `wrong_x` per theorem (changed constant or set for 22 main ones, a false conjunct `0 = 1` for the others), written by `review/gen_leandiag.py`.

## Findings on the notes
1. "Both regions are simply connected, so the integral does not depend on the path": not needed (no Cauchy on a non-convex region); the Cauchy-Riemann computation of finding 3 in leanstrip's report holds as written and is `diag_hasDerivAt`.
2. The segment -R <= x <= R of the line y = R is not interior to Omega_1 (points just below it with x < R, x - y > -2R are not in the region). There G is only continuous, which the tail integral needs; the gluing is used only for x < -R.
3. The disc B(-kappa, rho) of `cone_smooth_iff` lies in Re w <= -(X+1): w_t itself is outside it. The note's step 3 moves from w_t to the disc by the ODE (2) being real on the top line; that is `top_real_spread`, and it needs the ODE on the boundary line (`boundary_ode`).
4. Decay: with Re s = x + t exactly on the path, the first |x|/2 of the path has |Re s| >= |x|/2 >= |w|/4 (|y| <= |x|), so d(s) >= d(w)/4 (the note's "|s| >= |w|/3" also holds with sqrt 2); C = 200 with the coefficient bound taken in the form 4/min(-Re s, D0).
5. tau is continuous on the whole plane; the phase has a jump at t = tau(w) (a single t for each w), which `TopD_continuous` handles by dominated convergence at each point.

## Theorem A, step by step
| step | in Lean | hypothesis or not in Lean |
|---|---|---|
| 0 map | row 79 | nothing |
| 1 Lemma 1 | row 80, and `ZcR_ai_bound`, `Z1R_ai_bound` on all of Omega_c, Omega_1 | nothing |
| 2 two solutions | rows 81, 91, 92: both solutions on all of Omega_1 and Omega_c, path independence, holomorphic, real, ODE, unique, decay (C = 200) | `f_c` as the center's solution of the plane system (1) (checks A1 to A3, the algebra of h = -1 + e): not in Lean |
| 3 smooth iff real | row 93: `step3_closed`, `step3_difference` for E = f_c, no hypothesis on e | the factor p of f_c = p h, and "analytic in zeta means analytic in w and x" (Theorem 1 step 1): not in Lean |
| 4 delta along a path | `bfun_lip` type algebra only | the path integral of E, the argument of delta: not in Lean |
| 5 start, Lemma 2 | row 59 `c_*` | compactness of bounded holomorphic families, uniqueness: not in Lean |
| 6 the count | `count_*` | continuity of theta in (r, D), identification of arg delta with Phi: not in Lean |
| 7 one per m | monotone count | Cauchy estimate for dB/dL', parameter version of step 2: not in Lean |
| D = inf, Theorem B | `c_*` | ODE bounds S4 at kappa = inf, continuity in kappa: not in Lean |

## What went wrong, and next
- Loading Mathlib's closure (3 GB of .olean) from this disk takes 8 to 16 min per lean process, so all dev work ran in one long-lived `lean --server` on one concatenated file (`~/outleandiag/dev`), with an LD_PRELOAD shim that mlocks the mapped .olean files. At 09:47 the shim's 3 GB locked pages and another agent's memory restarted the sprite; afterwards: one process, a guard killing lean below 1.5 GB available, no more than 3.4 GB locked.
- First attempts that failed: `set W := OmD R m l` inside a theorem shadows the hypotheses that mention it (`u✝`); `]]` is a token under `open scoped Interval`; `Zlo_eq_Zst`, `Zup_eq_Zst` already exist in `StripLemma1`; `if_pos`, `Set.setOf_and` are deprecated here (warnings are errors).
- Next: `f_c = p h` with the plane system (1) and the identification with Theorem 1's solution (checks A1 to A3); step 4 (the path integral of E_c - E_1 using `diag_decay`).
