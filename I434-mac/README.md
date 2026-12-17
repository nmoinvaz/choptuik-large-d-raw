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

#214's arc family is one arc with mu = 0 and d = 1. The new families:

| family | arcs | gamma | density factor | complex parameters per node (nonlinear + linear) |
|---|---|---|---|---|
| `arc3` (arc density of degree 3) | 1 | quadratic (mu = 0) | e0 + e1 s + e2 s^2 + e3 s^3 | 5 + 4 |
| `cubic` (cubic arc) | 1 | cubic (mu free) | e0 + e1 s | 6 + 2 |
| `arc2` (two arcs) | 2 | quadratic (mu = 0) for each | e0_j + e1_j s for each | 10 + 4 |
| `cubic3` (cubic arc, density of degree 3; added 06:23 UTC) | 1 | cubic (mu free) | e0 + e1 s + e2 s^2 + e3 s^3 | 6 + 4 |

`cubic3` was added after `cubic` missed the fit requirement (below) and before any run of `cubic3`. It is fitted,
checked and run exactly as the other three, under the same criteria.

The coefficients c_n = n! sigma_n are the arcs' moments, exact sums of Pochhammer ratios (al)_k/(al + be)_k over the
coefficients of gamma^n, evaluated at a precision that covers their cancellation.

**Fit.** At each node w = 1.09, 1.10, 1.11 separately, by variable projection as in #214's `fit_arc.py`: the e's by
weighted linear least squares (weights 1/|c_n|, row n = 0 weighted 1e4), the nonlinear parameters by
Levenberg-Marquardt, from #214's arc fit at 1.10 and from random starts (fixed numpy seed), the best then continued to
1.09 and 1.11. Every parameter is then the quadratic in w through its three node values, p(w) = A + B t + C t^2 with
t = (w - 1.10)/0.01, so the family equals the per-node fit at each node. (#214 made its parameters linear in w from one
joint fit; three nodes fix a quadratic exactly.)

*Change to the fit (05:07 UTC, after the per-node fits and before any planted run of the new families; the criteria
below are unchanged).* The per-node fits (`pernode/`) jump between nodes: their parameters are poorly determined, and
the continuation from 1.10 lands on different solutions at 1.09 and 1.11. A family built from them is not smooth in w.
Between the nodes its sigma_n leave the quadratic in w through the data's by up to 3e-4 (arc3), 4.6e-3 (arc2) and
1e-2 (cubic), where the data's own quadratic is good to about 2e-5, and the planted arc2 family's Re x1 goes 13.38,
13.53, 13.34 across the nodes. The quadratic estimator of the crossing would then carry an error that has nothing to do
with the approximants. So the fit is now one joint fit of the three nodes with every nonlinear parameter linear in w,
p(w) = pA + pB (w - 1.10)/0.01, as in #214's `fit_arc.py`, while the e's are still projected out at each node
(`fit_rich.py --joint 1`, the default). Its starts are the 8 best per-node solutions at 1.10, each with pB from the
per-node continuation and with pB = 0. The family is still the quadratic in w through the three node values, which for
the nonlinear parameters is now their line.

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

## Fits (05:17 UTC, before any planted run of the new families)

`run_fit.sh` (fit, `check`, C1 per family). The fitted parameters are `rich_fit_<kind>.json`, here and in the code.
The fit error is `rich_family.py check`'s, at full precision: max over n = 1..22 of |log(sigma_family/sigma_data)|.

| family | fit error at 1.09, 1.10, 1.11 | fit requirement (<= 1e-5) | x1 at 1.09, 1.10, 1.11 (exact, the fitted family) | w_nat |
|---|---|---|---|---|
| arc3 | 7.95e-6, 9.56e-6, 8.37e-6 | met | 13.41307 + 0.10033i, 13.47995 - 0.01745i, 13.54433 - 0.13588i | 1.098522 |
| cubic | 3.20e-5, 4.38e-5, 5.26e-5 | **missed** | 13.43601 + 0.07251i, 13.49384 - 0.04108i, 13.55033 - 0.15763i | 1.096413 |
| arc2 | 1.57e-7, 1.16e-7, 1.25e-7 | met | 13.39337 + 0.10395i, 13.45806 - 0.01233i, 13.52147 - 0.12956i | 1.098943 |
| cubic3 (06:46 UTC) | 8.73e-6, 1.04e-5, 8.03e-6 | **missed** (at 1.10) | 13.41383 + 0.10267i, 13.47797 - 0.01943i, 13.54042 - 0.14153i | 1.098408 |
| arc (#214, for reference) | 9.2e-5, 7.5e-5, 8.4e-5 | | 13.43493 + 0.05484i, 13.50254 - 0.04904i, 13.56897 - 0.15525i | 1.095307 |
| real data, #203's estimator | | | 13.40094 + 0.10383i, 13.46562 - 0.01372i, 13.52899 - 0.13216i | crossing 1.09884 |

- The cubic arc misses the fit requirement: its best per-node fit at 1.10 was 3.9e-5 (`pernode/fit_cubic.txt`) and its
  joint fit 3.2e-5 to 5.3e-5. Its planted runs are information only.
- arc2 has several distinct joint solutions with fit errors from 1.6e-7 to 1e-5 (`fit_arc2.txt`). The best by cost is
  the family; the others are not run.
- Between the nodes, each joint family's sigma_n stay within 2.4e-5 (arc2), 3.3e-5 (arc3) and 5.0e-5 (cubic) of the
  quadratic in w through the data's (at 1.095 and 1.105), about the quadratic's own error.
- Every family's moments agree with a computation 40 digits higher to 4e-50 or better, and its series agrees with
  tanh-sinh quadrature of the integrals at 13.47 - 0.01i to 1.2e-48 (arc3), 3.6e-49 (cubic) and 1.2e-48 (arc2).
- The P1 planting shifts are -0.00352 (arc3), -0.00141 (cubic) and -0.00394 (arc2), against #214's -0.0003, because
  the better fits put w_nat near the data's crossing. So the P1 families are 2.35%, 0.94% and 2.6% from the data at the
  nodes (max over n), against 0.21% for #214's.
- C1 (`--mutate=wrong_node`) fires for all three (exit 1).
- cubic3 (fitted at 06:46 UTC, `run_after.sh`) misses the requirement at 1.10 by 4%. Its best joint cost, 6.83e-10, is
  a little above arc3's 6.79e-10 although cubic3 contains arc3 (mu = 0), so its fit stopped in a local minimum. Its
  planted runs are information only. Its moments agree 40 digits higher to 4.0e-50, its quadrature to 1.2e-48, C1
  fires, and its P1 shift is -0.00341.

## Runs

Scripts, run from `solver/independent_second_zero` of `wip/i434-planted-family`: `run_c4.sh` (C4, before and after;
`c4_compare.sh` compares), `run_fit.sh` (fits, check, C1), `run_planted.sh` (Z0, its verdict and C2 per family, then
N14 and its verdict), `run_after.sh` (`blend.py` on arc2, then cubic3's fit, C4 again on the final code, and
cubic3's runs). `run_info.sh` (the unshifted families without noise) was written but not run, since `blend.py` at
lambda = 0 gives the same input for arc2. Exit codes are in `exits.txt`.

### Checks and controls

| check | expected | result |
|---|---|---|
| C1, fit check with the data of the next node (`--mutate=wrong_node`) | exit 1 | exit 1 for arc3, cubic, arc2 (per-node and joint fits) and cubic3 |
| C2, Z0 with `--mutate_wshift 0.01` | exit 1 | exit 1 for all: crossings 1.105001 (arc2), 1.105001 (arc3), 1.105000 (cubic), 1.105001 (cubic3) |
| C3, `spread_verdict.py real.json real.json` | exit 0 | exit 0 (ratios 1, 70 of 70) |
| C3 with `--mutate=spread_x10` | exit 2 | exit 2 |
| C3 with `--mutate=admit_minus5` | exit 2 | exit 2 |
| C4, `c4_compare.sh` | exit 0 | exit 0: both JSON files identical byte for byte, logs identical apart from the wall times |
| C4 with `--mutate=digit` (one digit of the after JSON changed) | exit 1 | exit 1 |
| C4 again on the final code (ef083316, with cubic3), `c4_compare.sh c4_after2` | exit 0 | exit 0: the same |
| `blend.py --real` (lambda = 1 against `real.json`) | exit 0 | exit 0 |
| zero-noise recovery, Z0 | \|w_c - 1.095\| <= 0.005 | 2.4e-7 (arc2), 9.2e-7 (arc3), 4.7e-7 (cubic), 7.3e-7 (cubic3); all pass |

C4's logs carry each node's wall time ("[27s]"), so `c4_compare.sh` compares them with those removed; the JSON outputs
are compared with `cmp` as they are.

### Results against the bar

The spread is the primary set's half-range of x1 per node, median over the run's seeds; "admitted" is per node and
seed, out of 70; the crossing error is max over seeds of |w_c - 1.095|. The real data's spreads are Re 7.8e-4, 7.4e-4,
6.9e-4 and Im 1.3e-3, 1.1e-3, 1.0e-3, with 70 of 70 admitted at every node.

| family | fit error, max over nodes | run | admitted, min (median) at 1.09 / 1.10 / 1.11 | real/planted Re at 1.09 / 1.10 / 1.11 | real/planted Im | P1 crossing error | bar |
|---|---|---|---|---|---|---|---|
| arc3 | 9.56e-6 | Z0 | 70 / 70 / 70 | 36.5 / 47.4 / 61.8 | 170 / 121 / 95.3 | 9.2e-7 | not met |
| arc3 | | N14 | 50 (59.5) / 56 (60) / 43 (54.5) | 7.77 / 5.10 / 5.67 | 12.9 / 8.92 / 8.82 | 1.98e-6 | not met |
| arc2 | 1.57e-7 | Z0 | 70 / 70 / 70 | 33.8 / 33.6 / 33.8 | 117 / 96.9 / 85.6 | 2.4e-7 | not met |
| arc2 | | N14 | 51 (63) / 62 (64) / 42 (61) | 8.24 / 9.32 / 7.89 | 10.7 / 12.2 / 11.0 | 2.19e-6 | not met |
| cubic (fit missed) | 5.26e-5 | Z0 | 64 / 64 / 64 | 48.9 / 49.6 / 49.1 | 82.0 / 65.6 / 55.6 | 4.7e-7 | not met |
| cubic (fit missed) | | N14 | 45 (58.5) / 55 (59) / 41 (52.5) | 9.09 / 7.05 / 10.6 | 15.3 / 10.9 / 8.81 | 1.13e-6 | not met |
| cubic3 (fit missed) | 1.04e-5 | Z0 | 67 / 66 / 66 | 28.9 / 38.8 / 57.0 | 65.9 / 38.4 / 29.3 | 7.3e-7 | not met |
| cubic3 (fit missed) | | N14 | 50 (60) / 56 (60) / 44 (54.5) | 7.96 / 6.71 / 6.81 | 12.2 / 9.57 / 7.70 | 1.22e-6 | not met |
| arc (#214, for reference) | 9.2e-5 | no noise | 64 / 64 / 64 | 54.9 / 51.5 / 48.4 | 83.0 / 68.2 / 58.7 | 4.5e-8 | not met |
| arc (#214, for reference) | | 1e-14, 5 seeds | 45 (58) / 55 (56) / 49 (53) | 10.7 / 7.53 / 12.1 | 20.0 / 15.5 / 7.50 | 1.85e-6 | not met |

The N14 runs took 30 min (arc2, while another process held 6 cores), 19 min (arc3), 18 min (cubic) and 15 min
(cubic3). The verdict files are `verdict_<run>_<family>.txt`. #214's rows are `spread_verdict.py` on its
`info_noise0` and `info_noise1e-14` outputs (`verdict_I214_arc_*.txt`).

### Information: where the data's spread lives (`blend.py`, after the criteria's runs)

At each node the input is sigma_arc2 + lambda (sigma_data - sigma_arc2), with arc2 unshifted (its own fit, within
1.6e-7 of the data), and no noise. Only lambda = 0 has a known truth (arc2's own zero).

| lambda | half-range Re at 1.09 / 1.10 / 1.11 | half-range Im | admitted | crossing |
|---|---|---|---|---|
| 0 (arc2) | 2.4e-5 / 2.2e-5 / 2.1e-5 | 1.2e-5 / 1.1e-5 / 1.2e-5 | 70 / 70 / 70 | 1.0989432 (arc2's w_nat 1.0989433) |
| 0.1 | 2.4e-4 / 2.6e-4 / 2.5e-4 | 2.7e-4 / 2.7e-4 / 3.3e-4 | 65 / 65 / 65 | 1.0989316 |
| 1 (the data) | 7.8e-4 / 7.4e-4 / 6.9e-4 | 1.3e-3 / 1.1e-3 / 1.0e-3 | 70 / 70 / 70 | 1.0988370 |

lambda = 1 reproduces `I203-mac/v2/real.json` (the script's check, exit 0). So the data's spread is carried by its
difference from arc2, at most 1.6e-7 of each sigma_n (|log ratio|, n = 1..22). A tenth of that difference already
raises the spread tenfold and costs 5 approximants per node. All of it gives the data's spread with all 70 admitted.
On arc2 itself the estimator finds the crossing to 1.1e-7, and the difference moves the crossing by 1.06e-4, about the
half-width of #203's envelope (1.05e-4). The difference itself changes sign 9 or 10 times along n = 1..22 at each
node (`residual_per_n.py`, `residual_per_n.txt`), as a least-squares residual does, so its shape alone does not say
what it is.

## Verdict

**No family meets the bar.** No planted family as hard as the data without noise was found, so no planted crossing
error is offered as an error estimate for the real crossing 1.09884. Its stated uncertainty stays #203's envelope
1.09873-1.09894, a spread over approximants.

Reading:
- The richer families fit far better than #214's arc (arc3 9.6e-6, arc2 1.6e-7, against 9.2e-5). Without noise both
  admit 70 of 70 at every node, as the data does, where #214's arc and the cubic arc admit 64 (cubic3 66-67). So the
  admission half of the bar is reached without noise.
- Their approximants still spread 34-170 times less than the data's without noise (29-170 with the cubic arcs),
  about as #214's arc (48-83). A better fit, and two arcs instead of one, does not make the family harder for the
  approximants.
- With noise 1e-14 the spread rises to within 5-15 times the data's, and every family then loses approximants: 41-68
  of 70 are admitted per node and seed. Noise trades admissions for spread in every family. The data has both the large
  spread and all 70 admitted, a combination no family here reaches at noise <= 1e-14.
- The planting shift does not change this: arc2 unshifted (`blend.py` at lambda = 0) and shifted to w_p = 1.095 (Z0)
  give the same half-ranges to within 10%.
- `blend.py` places the data's spread in its difference from arc2, which is at most 1.6e-7 of each sigma_n. That is
  about 1e7 times the data's estimated coefficient error (at most 1.0e-14 to 1.3e-14 per node, an estimate from the
  fit plateaus in `I203-mac/v2/coef_err.txt`, not a bound). So the spread comes from a part of the data, structure or
  a smooth error, that the arc families do not contain, and not from random noise at the data's level.

What each figure is:
- Every spread is a half-range of x1 over approximant choices (#203's +-).
- Every crossing error is |w_c - w_p| on a planted family: an estimator error under that family. None is a bound.
- Every fit error is max over n = 1..22 of |log(sigma_family/sigma_data)| at a node.
- w_nat of a fitted family is that family's exact crossing; the families' w_nat (1.098522 arc3, 1.098943 arc2) are not
  estimates of the data's crossing, since they match the data only to their fit error.
