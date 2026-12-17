# I434-mac: richer planted second-zero families (arc density of degree 3, cubic arc, two arcs) against the data's spread

Machine: the Apple M5 MacBook Air (`mac`), one process at a time under `nice -n 10`, at most 4 threads, Python 3.14
(`/Users/nathan/venv-314`, mpmath's python backend).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/434 (follows #214, raw `I214-mac/`).

Code: `solver/independent_second_zero/` of nmoinvaz/choptuik-large-d, branch `wip/i434-planted-family`. The estimator is
#203's v2 (`lapl.py` and the summary in `second_zero.py`), unchanged.
Inputs: `I82-win2/sigF_w1.09_K45_J1500_p1280.json`, `sigF_w1.10_...` and `sigF_w1.11_...` of this repository, field
`sigma_str` only, and `I203-mac/v2/real.json` (the real data's approximants, #203).

## The families (forms fixed 2026-12-17 04:55 UTC, before any fit or planted run)

Each family is a sum of Laplace integrals over arcs, normalized to S(0) = 1:

    S(x; w) = sum_j int_0^1 e^{x gamma_j(s)} rho_j(s) ds  /  (the same at x = 0)
    gamma_j(s) = za_j + s (zp_j - za_j) + kap_j s (1 - s) + mu_j s^2 (1 - s)
    rho_j(s)   = s^(al_j - 1) (1 - s)^(be_j - 1) (e0_j + e1_j s + ... + ed_j s^d)

#214's arc family is one arc with mu = 0 and d = 1. The three new families:

| family | arcs | gamma | density factor | complex parameters per node (nonlinear + linear) |
|---|---|---|---|---|
| `arc3` (arc density of degree 3) | 1 | quadratic (mu = 0) | e0 + e1 s + e2 s^2 + e3 s^3 | 5 + 4 |
| `cubic` (cubic arc) | 1 | cubic (mu free) | e0 + e1 s | 6 + 2 |
| `arc2` (two arcs) | 2 | quadratic (mu = 0) for each | e0_j + e1_j s for each | 10 + 4 |

The coefficients c_n = n! sigma_n are the arcs' moments, exact sums of Pochhammer ratios (al)_k/(al + be)_k over the
coefficients of gamma^n, evaluated at a precision that covers their cancellation.

**Fit.** At each node w = 1.09, 1.10, 1.11 separately, by variable projection as in #214's `fit_arc.py`: the e's by
weighted linear least squares (weights 1/|c_n|, row n = 0 weighted 1e4), the nonlinear parameters by
Levenberg-Marquardt, from #214's arc fit at 1.10 and from random starts (fixed numpy seed), the best then continued to
1.09 and 1.11. Every parameter is then the quadratic in w through its three node values, p(w) = A + B t + C t^2 with
t = (w - 1.10)/0.01, so the family equals the per-node fit at each node. (#214 made its parameters linear in w from one
joint fit; three nodes fix a quadratic exactly.)

**Fit requirement (the issue's).** max over n = 1..22 of |log(sigma_model/sigma_data)| <= 1e-5 at each of the three
nodes, computed from the family itself at full precision (`rich_family.py check`). A family that misses it is reported
with its best residual, and its planted runs are information only.

**Planting.** As in #214: the family's own zero x1(w) near 13.5 is real at some w_nat, and the planted family with
crossing w_p is S_p(x; w) = S(x; w - (w_p - w_nat)). P1 is w_p = 1.095.

## Acceptance criteria (written 2026-12-17 04:55 UTC, before any fit or planted run; not changed afterwards)

These restate the issue's bar. Nothing here is loosened later.

- **Runs per family** (from `solver/independent_second_zero`):
  - Z0: `second_zero.py planted --family K --wp 1.095 --noise 0 --seeds 1` (no noise; the seed does nothing).
  - N14: `second_zero.py planted --family K --wp 1.095 --noise 1e-14 --seeds 1,...,10`. Each sigma_n is multiplied by
    (1 + 1e-14 (g1 + i g2)), g standard normal, as in #203 and #214.
- **Zero-noise recovery (each family's own check).** Z0 must find a primary crossing with |w_c - 1.095| <= 0.005 (P1's
  criterion of #203 and #214). The error |w_c - 1.095| is reported.
- **The bar.** A run meets the bar when both hold:
  1. at every node, the real-to-planted ratio of the primary set's half-range of x1 lies in 1/3 to 3, for Re and for
     Im separately. The planted half-range at a node is its median over the run's seeds, as in #214. The real values
     are those of `I203-mac/v2/real.json`: Re 7.8e-4, 7.4e-4, 6.9e-4 and Im 1.3e-3, 1.1e-3, 1.0e-3 at 1.09, 1.10, 1.11.
  2. at every node and in every seed, at least 66 of the 70 approximants (52 qhp, 18 Pade) are admitted.

  The bar is evaluated by `spread_verdict.py` on Z0 and on N14. The issue allows any noise <= 1e-14, so a family
  meets the bar when its fit meets the fit requirement and Z0 or N14 meets the bar. Both runs are reported either way.
- **If a family meets the bar,** its P1 crossing error, max over the seeds of |w_c - 1.095| in the run that meets it,
  is offered as an error estimate for the real crossing 1.09884. That is an estimator error on one planted family
  whose approximants spread as the data's do. It is not a bound and not a spread over approximants.
- **If none meets it,** the report says that no such family was found.
- **Controls that must fail** (each runnable as an option):
  - C1, fit check: `rich_family.py check --kind K --data DIR --mutate=wrong_node` compares the family at each node
    with the data of the next node. It must exit 1.
  - C2, recovery: Z0 with `--mutate_wshift 0.01` (the family crosses at 1.105 while the criterion tests 1.095). It
    must exit 1.
  - C3, verdict: `spread_verdict.py real.json real.json` (the data as its own planted run: ratio 1, 70 of 70) must
    exit 0; with `--mutate=spread_x10` (planted half-ranges times 10) or `--mutate=admit_minus5` (5 fewer admitted)
    it must exit 2.
  - C4, unchanged output: `second_zero.py planted` on the existing families (Kummer, seed 1, noise 1e-12; arc, seed 1,
    noise 0) before and after this task's change to `second_zero.py`, compared byte for byte with `cmp`.
- If a check or control does not behave as stated, the cause is found and reported first.

## Runs

(added as they finish)
