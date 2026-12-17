# I1092-mac: the corrected-NNLO closed form as a form-S seed (#1092): criteria, planted test, its prediction at D 245.64 and 263.6, and the seeds' starting residuals at D 250-2000

Machine mac (Apple M5 laptop, macOS 27), subagent of the coordinator, `nice -n 10`, at most 4 threads, no Newton
solves. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1092. Code on branch `largeD/i1092-nnlo-seed` of the
main repository. Python: `/Users/nathan/Source/venv-md720/bin/python` (hpkernel built 2026-12-09 with residual_s and the
Moebius horizon, python-flint 0.9.0, multidouble's Python package 7.2.0).

## Criteria (written 2026-12-17 03:05 UTC, before any result on a real state)

**Premise check (done before this file).** Form S's layout is in main (`hp/form_s.py`, `hp/src/form_s.rs`; unknowns p1,
c0 | node i: p, m, c | m_h | Delta, a slaved). Converged form-S states exist at D 245.6366 (`I1177-win2`), 250, 300,
360, 432, 1000, 2000 (`I1098-mac-a/ladder_records`) and 263.0 (`I1087-mm5`), all on the nodes 0.3, ..., 0.7 (0.703559 at
D 2000). D 263.5987 exists only as a held form-A chain state (`I1087-mm5/inputs/chain_anm_pin3_D263.5987.npz`). D 400
has no state.

**The seed.** beta~_D = sqrt(2(1 + 1/n)) (F + K1/2n + K2/2n^2) (notes/SECOND_ORDER.md 1.2), F the tuned D = inf profile,
K1 and K2 refitted on the `I126-mac` states with D <= 200 (kmax 6, D >= 20, the main fit choice, nothing held out),
by `solver/proof/la.py`'s lstsq. Delta from Track C (`hp/data/delta_series.csv` at 250, 300, 400; `hp/track_c.py`'s
estimate at 1000, 2000). The corrected NNLO (`nnlo_vs_solution.model_fields`, order 3) gives f, Pi, Psi at x = 0, the
nodes and x = 1; then p = (x Pi + x^2 Psi)/sqrt2, m = (x^2 Psi - x Pi)/sqrt2, c = f, p1 = Pi(tau, 0)/sqrt2,
c0 = f(tau, 0), m_h = (Psi - Pi)(tau, 1)/sqrt2. The time origin is shifted so that p1's fundamental is a multiple of
cos theta with the stored states' sign (hp's phase row, sum_j sin(theta_j) p1_j = 0). B = 1/a^2 is not an unknown:
form S's kernel slaves it, so the seed violates neither constraint.

**What each number is.**
- R(Omega) = rms(Omega_sol - Omega_cf)/rms(Omega_sol) over x = 0, 0.01, ..., 1 and the state's tau points (SECOND_ORDER
  1.2's measure): a measured deviation between two computed fields, not a bound.
- L(D) = 2.81e-4 (199/(D - 1))^3.02 (`solver/lit_gaps/eeg_consistency.py`): 1.50e-4 at D 245.64, 1.21e-4 at 263.6. An
  extrapolation of a measured law, not a bound.
- max|F|: the largest entry of hp's form-S residual (`residual_s`, double-double) in a stated layout. A residual, not a
  distance.
- dist: the largest |z_seed - z_sol| of each group (p1, c0, nodes' p, m, c, m_h) over that group's largest |z_sol|, and
  |Delta_seed - Delta_sol|, where a converged state exists at the same D and layout.

**Bars.**
- B1 (the issue's bar). With the refit above, R(Omega) at D 245.6366 (state `I1177-win2`, form S, full) and 263.5987
  (state `I1087-mm5/inputs`, form A, held chain) must satisfy L/2 <= R <= 2L at both D. R < L/2 is reported as a seed
  better than the law (B1-seed passes, the law's extrapolation fails). Information: the same at D 245.6366 on the held
  chain state (`I603-win2`) and at D 263.0 (form S, full), and the D-dependence between them.
- C1 (the issue's control). The same seed with K2 dropped must miss: R > 2L at both D. If it does not, B1 does not
  resolve K2, and the report says so.
- B2 (report, no threshold in the issue). The seed's max|F| at D 250, 300, 400, 1000 and 2000, in the layout of the
  converged state at that D (at 400: D 432's layout with ks = 1.5n + 20, Taylor steps planned from the seed), and its
  dist at 250, 300, 1000, 2000. Against two alternatives in the same layouts: (a) the ladder's own starting guess at
  that D (`start.npz`, a 1/n extrapolation from the ladder's lower neighbours), (b) a degree-3 fit in 1/n of the scaled
  form-S full solves at D 216.13, 228.13, 245.64, 263.0 (`form_s.scale_s`, as `form_s.py jump` fits), the states at hand
  when #1092 was written, resampled in theta to the target M. Verdict per D: which seed has the smaller max|F| and
  dist. The K2-dropped seed is reported beside it.

**Planted test (P, run before B1 and B2).** Through the same code path as the seed (fields to form-S vector, gauge,
Delta):
- P1. From the converged state at D 250 and at D 1000: its own node fields (Pi, Psi, f from p, m, c; p1, c0; m_h), its
  time origin moved by a known 0.37 rad (Fourier shift), and Pi, Psi scaled by (1 + delta x cos theta) with delta = 0
  and 1e-6. Pass: at delta = 0 every group's dist <= 1e-12 and max|F| <= 10 x that of the state rounded to float64; at
  delta = 1e-6 the reported dist of p and m equals the planted one (computed from the state directly) within 2%, and
  max|F| is at least 100 x the delta = 0 value.
- P1 controls, each must fail P1: `--mutate=phase` (no gauge shift), `--mutate=pm` (p and m swapped in the map).
- P2. The refit and prediction on planted fields: `nnlo_closed_form.planted_records` (a known profile with known K,
  plus the known remainder) at the I126-mac D and at the test D, refitted on D <= 200 by the same la.lstsq code: the
  predicted R(Omega) at the two test D must equal the R(Omega) with the true K within 5%, and K1, K2 of nu = 1, 3 must
  be recovered within 1e-3 and 3e-2 (relative; nnlo_closed_form's P1 tolerances).

A control or a P criterion that fires on real data stops the work until the cause is known; no threshold is changed
after this file is pushed.

## Runs (UTC 2026-12-17)

- `p1/`: P1 at D 250 and 1000 and its two controls (`exits.txt`; under `--mutate`, 0 means the control fired). PASS,
  both controls fire.
- `fields/`: the test states' fields (`nnlo_seed.py extract`). Form A's horizon series in u diverges at all four test
  states (the first run's overflow, kept in `extract.log`'s history), so x >= 0.7 comes from form S's own horizon
  series (form-A states with a and a_h dropped, Moebius a = 8, ks 1.5 n + 20). Continuity at x = 0.7: 2e-17 to 4e-17,
  1.2e-12 for the held chain state at D 263.5987.
- `p2/`: P2 (planted refit and prediction). PASS.
- `b1/`: B1 and C1 (`predict.log`), the refit's K (`K_dmax200.json`), and the same with F fitted too
  (`*_Ffit.*`, information).
- `b2/`, first run (this commit): the seeds at D 250, 300, 400, 1000, 2000 and D 2000 on nodes ending at 0.7
  (`seed_D2000_x07.*`). At D 2000 the horizon series at x = 0.7 does not converge for any seed (horizon block 1.6 to
  8.7, against 5e-8 on the state's last node 0.703559), so that layout is replaced in the second run by alternative (b)
  in the state's layout. `start.npz` of the ladder is the held solve's solution (kfreeze 13), not the jump's guess.
