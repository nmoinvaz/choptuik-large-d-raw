# I1230-mm5/rb_test: does the frozen solve need R_B? Criteria, written before any run

Machine mm5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1230.
Written 2026-12-05 22:58 UTC by the clock (the first draft said 23:03, a guess; corrected before any run), before the script `rb_test.py` was written or run.
Authority: t5 to mm5 (#1230), 2026-12-05, after step 0 was accepted. The test, in t5's words:
"The question is whether, with the 24 coordinates frozen at their true values, the rest of the solve still needs R_B. Test that directly at the planted D 1000 state z0
(our full solve): 1. R_B(z0) = F_full(z0) - F_noB(z0): two F evaluations. 2. With K, V and U = orth(K V) as freeze.py forms them (n 24), report max|(I - U U^T) R_B(z0)| and the Delta shift
that dropping R_B causes in the frozen solve, e_D^T P K^-1 (I - U U^T) R_B(z0), with P = I - V V^T. Also report gain_P times the first, as freeze.py bounds it.
3. Pass rule: band 1 can be dropped when the coordinates are frozen at true values if that Delta shift is at most 1e-26 and the projected residual is at most 1e-27 relative to max|R_B|.
Control: replace V by a random orthonormal basis of the same size (freeze.py's --vctl=random); the shift must then exceed 1e-20. Log hpkernel.__file__ and its version."
(t5 dropped my earlier plan, the chord with R_B removed: its residual F_noB(z) - F_noB(z0) vanishes at z0 by construction, so convergence there says nothing about band 1.)

## What is evaluated

| item | definition |
|---|---|
| z0 | `I1129-mac/planted/start/D1000_zJ0.5.npz`: D 1000, N 499, M 48, L 289, one node x_J = 1/sqrt 2 (z_J 0.5), kfreeze 31, kc 240. The same start #1129's K and freeze runs used |
| F_full | hp's form-S residual `residual_s` at ks 1517, Moebius a 8 (`planted_s2.KSF`, `AF`): the full system the freeze runs solve |
| F_noB | the same residual at ks N - 1 = 498, a 2 (`planted_s2.A0M`): F_A0, the factored form without bands 1 and 2 |
| R_B(z0) | F_full(z0) - F_noB(z0), rows summed over the eight parts and differenced at 1024 bits (`planted_s2.hp_rows`, `sub`): `band0` of `planted_s2.py kmat` |
| K | `I1129-mac/planted/s2/K_D1000.npz` (J_A0 in 8 parts, B in 49 columns) at 640 bits, assembled by `freeze.kmats` |
| V, U, P | `freeze.ritz(Ki, L, k=28)` and `freeze.frozen(..., bar=1.144e-25)` with `--nmax=24`, as the n 24 chord run formed them; U = orth(K V), P = I - V V^T |

## Quantities reported

1. R_max = max|R_B(z0)|, and the rows it sits in.
2. r_proj = max|(I - U U^T) R_B(z0)|, and its ratio to R_max.
3. shift = e_D^T P K^-1 (I - U U^T) R_B(z0), signed, with its magnitude. Also e_D^T P K^-1 R_B(z0): the two are equal because K^-1 U lies in span V, so P K^-1 U = 0; the equality is a check (below).
4. gain_P x r_proj (freeze.py's bound on |shift|; the bound must hold), and gain_P x R_max.
5. For both V (K's near-null vectors) and the control V (random orthonormal, seed 7, same n).

## Reading of the pass rule (fixed now)

- "The projected residual at most 1e-27 relative to max|R_B|" is read as r_proj / R_max <= 1e-27. The other reading, the absolute r_proj <= 1e-27 (freeze.py's criterion ii is gain_P x r_proj <= 1e-27),
  is reported beside it, with gain_P x r_proj against 1e-27; if the two readings give different verdicts I say so and t5 chooses.
- **PASS (band 1 can be dropped)**: |shift| <= 1e-26 and r_proj / R_max <= 1e-27, with V from K. **FAIL** otherwise. A pass needs the control to fire.
- The frozen Delta offset of #1129 (+1.4450e-26 at h 1e-17, from the frozen term h |V^T e_D|^2) is a different thing and is not part of this shift.

## Checks that gate the verdict (each must be able to fail)

| id | check | pass | control that must fail it |
|---|---|---|---|
| K1 | the kernel's F reproduces #1129's: max over rows of \|F_noB(z0)_mine - FA0_stored\| (`I1129-mac/planted/s2/z0_hpeq_D1000.json`, key FA0, 289 strings at 330 digits) | <= 1e-100 | `--mutate=kernel`: row 150 of mine shifted by 1e-90 must fail |
| K2 | R_B(z0) agrees with #1129's independent profile value RB1 + RB2 (same JSON; S1 there: 4.803e-127, bar 1e-70) | max abs difference <= 1e-70 | `--mutate=rb`: R_B scaled by 1 + 1e-6 must fail |
| V1 | V reproduces the n 24 chord run: n = 24, sigma_24 = 5.223e-28 and sigma_25 = 2.505e-23 (4 digits, from `freeze/chord_h1e-17_n24.log`), \|V^T e_D\|^2 = 1.445e-09, gain_P = 2.334e+20 (4 digits) | all four equal to 4 digits | `--mutate=bar`: bar 1e-30 gives n != 24 and must fail |
| I1 | identity: shift from (I - U U^T) R_B equals shift from R_B | relative 1e-30 | `--mutate=dropU`: U from K V without its last column must fail |
| B1 | freeze.py's bound: \|shift\| <= gain_P r_proj (1 + 1e-12) | holds | (the bound holds for any V; the random-V run is a second case, not a control) |
| C1 | control: V random orthonormal, n 24, seed 7: \|shift\| > 1e-20 | exceeds | if the control's shift is <= 1e-20, the test cannot tell V's role: no verdict, reported as such |

A control counts as fired only with its FAIL line, rc 1, no traceback, and the FAIL for the intended reason. The verdict (PASS or FAIL of the pass rule) is separate from the checks: a check that fails stops the verdict.

## Kernel identity

The script prints `hpkernel.__file__`, `hpkernel.isa()` and the crate versions its library names (`factored_check.kernel_report`), python-flint's version, and the worktree's commit.
Every kernel installed here (`~/venv-i1157`: multidouble 6.4.0, multishoot 5.3.2; also venv-314, md680, rz) rejects #1129's one-node layout (`python.rs`: "need at least two nodes"), so the first run (23:00 UTC) stopped at construction, with no number computed.
The run therefore uses a kernel built from #1129's own branch: worktree `~/Source/choptuik-1129` at 7ef20bd5 (`wip/i1129-factored`), multishoot 4.1.0, multisolver 0.2.2, multidouble 5.1.0 patched to git 09f1118, `RUSTFLAGS=-C target-cpu=native`, release profile, installed as the site `~/Source/site_i1129_n1` (`build_kernel.sh`; `--site=` puts it first on sys.path; python 3.14 from venv-i1157, with `-I`).
K1 is the check that its F equals #1129's at z0, to 1e-100.

## Resources

2 solver threads per F evaluation, `nice -n 10`, one process at a time, beside #1203's jobs (15 threads); the freeze projector's mpmath and arb parts are single-threaded.
Output: `rb_test.log` (stdout), `rb_test.json` (the numbers), and the control and mutation logs, in this folder.
