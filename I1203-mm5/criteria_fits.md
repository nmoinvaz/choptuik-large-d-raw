# criteria_fits.md: #1203 step 4, fits of gamma(eps) with eps = D - 3

Written 2026-12-06 00:28 UTC (clock), before any fit ran. Code: `fits/fit_gamma.py` (sha256 6be0d075f66b0fd30388a4a3c5b07dcd9bff01536400c6bb435dc659b4838266). Status words as in AGENTS.md.

Question: does gamma go to 0 as D goes to 3? What these fits can say is only whether the nine values from eps 0.044375 to 1 look like
a power law through zero (PL), or like a law with a nonzero limit (OFF), and by how much that call depends on the fit choices.
They say nothing about eps below 0.044375 beyond that extrapolation. The result is numerical evidence, not a bound.

## What was seen before this file

* The nine gamma values (they are the data) and, by hand, the local ln-ln slopes between neighbors. No fit was run. The curvature
  of the planted T0 truths and the gamma0 of T1 and T2 were chosen with that in view.
* `fit_gamma.py` ran only on made-up data: `selftest` (exact synthetic laws and its two mutations), a timing of 3 draws of three
  truths with made-up anchors (gamma 0.15 at eps 0.044375, 0.33 at eps 0.3), and one smoke run of `planted --draws=3` and `real` on a
  made-up table (gamma = 0.05 + 0.3 eps^0.5 (1 - 0.1 eps)). No real value passed through it. The first version of section 3 dropped
  OFF variants that did not describe their window; the smoke run showed that would leave nothing at sd 1e-5, so it was removed
  before this file was published.
* The real gamma at eps 0.044375 and 0.3 is used as the planted truths' anchor (section 4). That is the only use of real values
  before this file is published.

Step 4 starts when D 3.0625's roots exist and the table passes its checks. Order: table, selftest and its mutations, planted truths and
their controls, then the real fit and its control.

## 1. Data (`fit_gamma.py table`)

Nine points, gamma at the finest resolution of each D:

| eps | D | gamma from | resolution |
|---|---|---|---|
| 0.044375 | 3.044375 | `hp/data/gamma_tau_lowD.csv` | M' 160 |
| 0.05, 0.0625, 0.075, 0.1, 0.2, 0.3 | 3.05 ... 3.3 | `I1203-mm5/grid/grid_gamma.csv` (D 3.0625 added) | M' 128 |
| 0.5, 1 | 3.5, 4 | `hp/data/delta_dd_lowD.csv`, the clean row of largest M with a gamma | M 128, M 80 (that file's own resolution) |

Checks, each exit 1 when it fails: the nine eps equal this list; every row found once; gamma times lambda equals 1 to 1e-15 where a
lambda is stored (the 3.5 and 4 rows have none); the change from the next lower resolution is at most 1e-7 in gamma; the inputs'
sha256 are written into the table. Control: `--mutate=gamma` adds 1e-9 to one gamma and must fail.
Not checked: that the delta_dd file's gamma at D 3.5 and 4 is the same quantity (1/lambda on the tau-mapped grid) as the other
seven. Its source rows are named in the table; this is an assumption, stated in every result.

## 2. Laws and variants

* PL: gamma = A eps^p. OFF: gamma = gamma0 + b eps^q, b > 0, q in [0.01, 5], gamma0 in [-1, 1].
* 16 variants per law: space (fit gamma, or fit ln gamma) x eps_max in {1, 0.5, 0.3, 0.2} x eps_min in {0.044375, 0.05}. Every
  window has at least 5 points.
* Least squares in the stated space, no weights. PL in ln gamma is linear regression; PL in gamma and OFF in gamma are variable
  projection over the exponent (600-point log grid on [0.01, 5], then a bounded refinement); OFF in ln gamma is 25 multi-starts of
  `scipy.optimize.least_squares` (q0 in {0.1, 0.25, 0.5, 1, 2} x gamma0 in {-0.1, -0.03, 0, 0.03, 0.1}).
* A variant is "at a bound" when it did not converge, or its exponent is at an end of the search (gamma space: the first or last
  node of the 600-point grid; ln gamma space: q below 0.011 or above 4.95), or |gamma0| exceeds 0.99.

## 3. Verdict, from OFF's gamma0

tau = 0.02. The verdict uses the gamma0 of all 16 OFF variants.

| verdict | rule |
|---|---|
| OPEN | a variant is at a bound or did not converge |
| ZERO | every gamma0 in [-tau, tau] |
| POSITIVE | every gamma0 at least tau |
| NEGATIVE | every gamma0 at most -tau |
| OPEN | none of the above (the range straddles a threshold) |

A law *describes* a window when its max residual in gamma there is at most 1.4e-6 (100 times the largest resolution change in the
table, 1.4e-8). That count is reported with every result and does not enter the verdict: a law that describes none of its windows
makes its gamma0 an extrapolation of a poor fit, and the reader sees that.

Reported next to the verdict: how many windows PL and OFF describe; the ranges of p (PL) and q (OFF) over all 16 windows and over
the windows each law describes; the range of gamma0. **Each range is a spread over fit choices: not an enclosure, not a standard
error.**

## 4. Planted truths (`fit_gamma.py planted`), run before the real fit

Each truth passes through the real gamma at eps 0.044375 and 0.3 and is sampled at the nine eps.

| truth | form | parameters | the right call |
|---|---|---|---|
| T0 | A eps^p (1 + c eps) | c in {0, -0.1, -0.25}; A, p from the anchors | ZERO |
| T1 | gamma0 + b eps^q | gamma0 in {0.03, 0.05, 0.10}; b, q from the anchors | POSITIVE |
| T2 | gamma0 + b eps^q | gamma0 in {-0.03, -0.05}; b, q from the anchors | NEGATIVE |

Noise: Gaussian, sd 1e-7 and 1e-5, 100 draws per truth and sd, seeds `SeedSequence([20261206, truth index, sd index])`. The same
`all_fits` and `verdict` code runs as on the real data.

* **P1 (pass rule).** No wrong call at sd 1e-7 for any truth, c = -0.25 included. A wrong call is ZERO on T1 or T2, POSITIVE on T0
  or T2, NEGATIVE on T0 or T1. P1 fails: the work stops, nothing is run on real data, and tau, the windows and the bars are not
  loosened. OPEN is not a wrong call.
* **P2 (power).** A class is quoted on real data only if every truth of its class reached it in at least 50% of the sd 1e-7 draws:
  ZERO needs T0 with c in {0, -0.1}; POSITIVE needs all T1; NEGATIVE needs all T2. Otherwise the real verdict is reported OPEN and the
  reason is given. T0 with c = -0.25 is a stress for P1 only.
* sd 1e-5 and the coverage of the true exponent by the spread (p for T0, q for T1 and T2) are reported, not scored (the coverage is over all 16 windows). The real result
  quotes the coverage next to its spread as "the planted truths' spread covered the true exponent in x% of draws".

## 5. Controls (each must fire)

| control | expected |
|---|---|
| `selftest` (exact laws) | exit 0; with `--mutate=tau0` or `--mutate=noneg` exit 1 |
| `planted --mutate=tau0` (tau = 0) | exit 1, or the ZERO class not quotable (T0 below 50% ZERO) |
| `planted --mutate=noneg` (NEGATIVE folded into ZERO) | exit 1 (T2 called ZERO) |
| `table --mutate=gamma` | exit 1 |
| `real --mutate=swap` (gamma of D 3.1 and 3.2 exchanged, `--compare` the real output) | exit 1 when OFF's widest-window residual rises 10 times or OFF describes fewer windows; if it does not fire, it is reported as not firing |

## 6. What is quoted

The verdict class (only if P1 passed and P2 allows it), the three ranges, the number of windows described, the planted coverage, and
this file's name. No point value of gamma0 or of an exponent. A ZERO verdict means gamma0 within +-0.02 for the windows OFF
describes, not that gamma tends to 0 as D tends to 3. Any result that disagrees with the grid CSV or the published values is
reported as a discrepancy.
