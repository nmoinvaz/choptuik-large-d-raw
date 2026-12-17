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

**Relayout check (R, written 2026-12-17 before its first run at 03:26 UTC, the birth time of
`r/relayout_run1.log`).** The second B2 run moves the last node of the states of (b) from 0.7 to 0.703559 (D 2000's
layout) by each state's own horizon series (`horizon_q_s`). Check: `nnlo_seed.py relayout
--state=I1087-mm5/D263/tail/release_ls_h23_D263.0000.npz --x=0.7035589258590665` moves the D 263.0 state's last node
so and evaluates hp's residual at D 263.0 on the new nodes, Taylor steps planned from the moved state. Pass: max|F| <=
1e-12, under 1/100 of (b)'s 1.45e-7 at D 2000, so that the move cannot account for (b)'s
residual there. Control `--mutate=keep` (nodes moved, the old node values kept) must give max|F| >= 1e-6.

**Information, the issue's own two claims (written 2026-12-17 03:37 UTC, before these ran; no bar).** #1092 says the
closed form's error in Omega is about 3e-5 at D 400 and 3e-7 at D 2000, "so it beats a rescaled stored state at large
D". (i) R(Omega) of the same refit against the converged form-S states at D 250, 300, 1000 and 2000 (fields by
`nnlo_seed.py extract`, form S's own horizon series), beside L(D). (ii) B2 gains seed (c): the D 263.0 state rescaled
to the target D (`form_s.scale_s`, degree 0 in 1/n, resampled), the issue's "rescaled stored state", in the same
layouts. Reported as measured.

## Runs (UTC 2026-12-17)

Each folder holds its commands as run (`run.cmd`; R and P at its top name this machine's raw clone and Python), the
logs, the JSON and `exits.txt` (under `--mutate`, exit 0 means the control fired).

- `p1/`: P1 at D 250 and 1000 and its two controls. PASS at both D; `--mutate=phase` and `--mutate=pm` fire.
- `fields/`: the test states' fields (`nnlo_seed.py extract`). Form A's horizon series in u diverges at x = 0.7 at the
  four test states (`extract.log`: horizon continuity 7.9e160 and 2.1e57 for the two form-A states), so x >= 0.7 comes
  from form S's own Moebius series (form-A states with a and a_h dropped, a = 8, ks 1.5 n + 20; `extract_A.log`).
  Continuity at x = 0.7: 2.1e-17 (245.6366, form S; `extract_S245.log`, rerun bit for bit), 2.8e-17 (263.0), 3.9e-17
  (245.6366, held chain) and 1.2e-12 (263.5987, held chain).
- `p2/`: P2 (planted refit and prediction). PASS.
- `b1/`: B1 and C1 (`predict.log`, PASS), the refit's K (`K_dmax200.json`), and the same with F fitted too
  (`*_Ffit.*`, information).
- `b2_run1/`: the first B2 run's D 2000 seeds on nodes ending at 0.7. There the horizon block is 1.6 to 8.7 for every
  seed, against 5.1e-8 on the state's last node 0.703559, so the later runs put alternative (b) in the state's layout
  instead.
- Correction to the criteria: alternative (b)'s states are not "the states at hand when #1092 was written". #1092
  was opened 2026-11-25; the full solves at D 216.13, 228.13 and 245.64 were pushed 2026-12-05 (`I1177-win2`) and the
  one at D 263.0 on 2026-12-02 (`I1087-mm5`). (b) is what the stored solves give now.
- `b2/`: the fourth B2 run (`run.cmd`, 3 threads beside the extraction of `fields_info/`): the seeds at D 250, 300,
  400, 1000, 2000, with (c) and the converged state rounded to float64 as the floor of a float64 seed. Each seed of the
  first run (commit e01b54ff) has the same max|F| and distance in it, bit for bit. Correction to the criteria: alternative
  (a), `start.npz` of the ladder, is the held solve's solution (kfreeze 13), not the jump's guess; Track A's guesses
  are read from the jump logs instead (`nnlo_seed.py table`).
- `fields_info_run1/`: the first run of information (i). `nnlo_vs_solution.state_fields` steps by 0.02 between nodes,
  and that diverges past D 263: fields of 1e12 at D 300 and 1e95 to 1e199 and NaN at D 1000 and 2000, so its R is 1 or
  NaN there (`predict_info.log`, exit 1). D 250 was fine (R/L 1.008).
- `fields_info/`: information (i) again, with `nnlo_seed.py extract` stepping by the solver's plan and exiting 1 on a
  field that is not finite or above 1e3; its control, `--steps=0.02` at D 300, exits 1. R(Omega) is 1.439e-4 (R/L
  1.008) at D 250 and 8.364e-5 (1.018) at 300, then 1.350e-5 (6.28) at D 1000 and 1.558e-5 (58.9) at 2000, while the
  exact-profile floor follows L (2.29e-6, 2.87e-7): the closed form's central profile is off by 7.0e-6 and 8.0e-6
  there, and twice that is R. With F fitted (`predict_info_Ffit.*`): 1.308e-5 and 1.587e-5. predict exits 1 because
  its B1 verdicts fail at D 1000 and 2000; those are not bars here.
- `fields_recheck/`: the four test states' fields again with the planned steps, and B1 from them (exit 0): R moves by
  at most 1.9e-6 relative, so B1 stands as quoted.
- `r/`: R (`run.cmd`, three runs; `exits.txt` lists them). As written, with the move in float64, it FAILS: max|F|
  1.1e-9 against the bar 1e-12, because the D 263.0 state rounded to float64 is at 1.6e-8 on its own nodes, in its
  horizon block (ks 810), so no float64 vector can meet that bar there. The cause known, R was rerun with the moved
  state kept in double-double (`--dd=1`), the bar unchanged: max|F| 1.5e-27 on the new nodes (in the last segment,
  0.6 to 0.703559), against 1.9e-27 on its own nodes, PASS, and the control `--mutate=keep` fires (5.5e-4). The first
  two runs named the residual's blocks wrongly (by the unknowns' layout, not the rows'); the third names them by
  `form_s.blocks_s`. `relayout_run1.log` and `relayout_keep_run1.log` are the first run's logs.
