# #1224: readers of the Δ tables that parse D with float()

Status: IN PROGRESS. Sections below are filled in order; a pass rule is written before its check runs on real data.

## 0. Classification rule (written before any real-data run)

A *reader* is a .py file (tracked in main at 0bdd0044) that opens one of the D-keyed tables in `hp/data/` and takes D from a
row. Each *use* of D in a reader gets one class:

| class | rule | effect of float(D) |
|---|---|---|
| (a) display | D only reaches a plot axis, a label, a print or a filter threshold far from any stored D (a window like `D >= 100`) | none that reaches a quoted number |
| (b) key or match | D is a dict key, a set member, an equality or `abs(d1-d2) < tol` match, a sort key, or a join between tables | a float key collides if two distinct decimals share one double (spacing 2.8e-14 at D 128-256, 1.4e-14 at 64-128), and misses if the other side is not the same double (a computed D such as `D0 + k*h`, or a table whose text differs in digits) |
| (c) numeric | D (or a function of it) is a regressor or abscissa of a fit, an interpolation, an extrapolation, a difference quotient or a model value, **and** Δ or a quantity built from Δ at D ≥ 100 is used with a tolerance finer than about 1e-15 | the abscissa moves by up to half an ulp (1.4e-14 at D 128-256); the model value moves by `|dΔ/dD| * 1.4e-14` (about 2e-18 near D 250) |

Tie-breakers.
- A use that mixes classes takes the strictest one (c over b over a).
- (c) needs a path from `float(D)` to a quoted number. A (c)-shaped use that only feeds a plot, or whose result is quoted
  to fewer than 12 digits, is (a) and noted as "c-shaped, quoted coarse".
- A use whose D is below 100 and whose quoted result has no digit below 1e-15 is (a) with a note.
- A use that already reads the exact decimal (`Fraction`, `Decimal`, `mp.mpf(str)` kept as the string, or the `D_str`
  column of `lam_gauge_fit.py`) is *exact* and listed apart.
- A reader that never parses D (it reads only Δ columns by row order or by a precomputed key) is "no D".
- "Quoted number" means a number printed in README.md, the papers, notes/ or `check_numbers.py`'s targets, found by
  grep on the changed digits.

Pass rules for the changed-number test (step 3), fixed before the runs:
- A quoted number is *changed* if its printed digits (to the digits quoted in the file) differ between the float(D)
  and the exact run. A change below the quoted error bar is listed as "within error"; one at or above is listed
  as "exceeds error".
- A patched copy passes its control if a deliberately worse reading (D rounded to float32, or D shifted by 1e-9) moves the
  number by much more than the float(D)-to-exact difference, so the runs can see a D shift at all.
- The proposed check passes if it exits 1 on a tree that contains a known (c) reader (the unpatched one) and exits 0 on
  the tree where that reader is converted.

### 0.1 Amendment to the (c) rule, before any reader was run

The first draft limited (c) to D ≥ 100. #1218 (the direct rows at D 250-265, err 1e-21 to 1e-25) and the qd rows at D 67.7-73
(err 2.4e-23) show that what counts is the size of the shift against the row's err, not D alone. So (c) is decided by the
effect size δΔ = |dΔ/dD| · |float(D) − D| of each row the reader fits or differences, against the err the reader gives that row
(or the digits it quotes): a use is (c) when some row it fits has δΔ ≥ 0.1 × its err, or δΔ ≥ 0.5 of the last quoted digit.
D ≥ 100 is then a typical case, not the rule. The 1e-15 tolerance in the first draft is dropped.

### 0.2 Step S1: per-row sensitivity table (run before the readers)

`~/out1224/row_sensitivity.py` gives, for each row of each D-keyed table, δΔ = slope(D)·(float(D) − D), with D exact
(Fraction(Decimal(s))) and slope the secant of `delta_all.csv`'s Delta column between the nearest rows at least
max(0.01, 1e-4·D) away on each side. It also gives z = δΔ/err for the table's own err column.

Pass rules, fixed before the run:
- C1 (control against known numbers): for the seven direct rows D 253.06821491606533, 255.05502977642467, 256.5686101485725,
  258.06797467813294, 259.89943950473935, 259.903, 265.08, |z| must match t5's list in #1218 (45, 57, 11047, 24, 44, 489, 256)
  within 10% each. If not, S1 is not trusted and the table is not used.
- C2 (sign): dh370's shift in #1218 is P(D_dec) - P(D_float), so δΔ = Δ(float(D)) - Δ(D) has the opposite sign: z must be
  positive at D 256.5686101485725 (+1.1e4) and negative at D 259.903 (-4.8e2). The convention is checked, not assumed.
- C3 (mutation): feeding the script D rounded to float32 instead of float64 must raise max |z| by at least 1e5.

### 0.3 Step P: premise test, "Δ is the value at the exact decimal of D" for the tables beside delta_all.csv (written before it ran)

#1218 and #1219 tested this for the direct and ladder_fit rows (D ≥ 216). `hp/review/rv2_data.py:11` says of the dd rows "every D is
the float the solver ran at", and `solver/quadform/algfit.py` says some qd rows carry a D rounded to 4 decimals. So the premise is
tested here for the tables whose rows the (c) readers fit: delta_qd.csv (D 67.74-73.0), and the dd rows of delta_dd.csv at D 45-60.1.

Test: for rows whose δΔ (S1's secant slope times float(D) − D) is ≥ 1e-17 in magnitude, compare the scatter of Δ about a smooth fit when
the abscissa is (X) Fraction(Decimal(D string)) and (F) float(D string).
- qd: Chebyshev polynomial of degree k = 6..14 in D over all 53 rows of delta_qd.csv, least squares in mpmath at 60 digits; rms
  residual over those rows, X against F.
- dd: for each dd row of D 45-60.1 with |δΔ| ≥ 1e-17, the leave-one-out prediction from a degree-4 polynomial through its 8 nearest
  neighbours (4 each side, by D), X against F; rms of (prediction − Δ) over those rows.
Pass rules:
- P1: for qd at every k in 8..12, rms(X) ≤ 0.1 × rms(F), and rms(F) ≥ 3e-18. Then the premise holds for qd rows (exact decimal).
- P2: for dd, rms(X) ≤ 0.5 × rms(F) with at least 30 rows. Then the premise holds for dd rows. If rms(F) ≤ 0.5 × rms(X) the premise is
  false there (Δ is at the double) and the audit's "exact" reading would be the wrong one for those tables. Anything between: undecided.
- P3 control: shift every Δ by +δΔ_i (the emulation of an exact reader fed float D) and the verdicts must swap, X worse than F by the
  same ratio. If they do not swap, the test cannot tell the two readings apart and the premise stays untested.

#### 0.3a Result of step P as first run, and amendments (before further runs)

First run (`~/out1224/premise_test.py`, `premise_test.txt`): qd, k = 12: rms residual about the smooth fit 8.3e-18 with the exact decimal as abscissa (X)
and 6.0e-24 with float(D) (F). P1 as written (X ≤ 0.1 F) is not met, and the reverse holds by 1.4e6: **the qd rows were solved at the double,
not at the decimal.** P2 (dd, rms of LOO errors) is undecided: the rms is 2.6e-14 for both readings, set by a few outliers, not by the
rows' 3-7e-18 scatter. P3 as written (shift Δ by +δΔ and the verdict must swap) was misconceived: it assumed X-true data. It gave X/F = 2.0
at k ≥ 9, which is the right outcome for F-true data (the shift doubles the X residual and sets the F residual to |δΔ|).

Amendments, written before the next runs:
- P3b (control, replaces P3): shift Δ by −δΔ_i, which turns F-true data into X-true data; the test must then give rms(X) ≤ 0.1 rms(F) at
  every k in 10..14 for qd. If it does not, P1 cannot tell the readings apart and its verdict is void.
- P2b (dd, robust): over the dd rows of D 45-60.1 with |δΔ| ≥ 1e-17, take the paired |e_F| − |e_X| of the LOO errors for the rows with both |e| < 1e-15
  (outliers out). F-true if the median is negative and a sign test gives p ≤ 0.05; X-true if the median is positive and p ≤ 0.05; else undecided.
- P4 (direct rows D ≥ 250, a replication of #1218's verdict by independent code sharing only the table): weighted least squares of Δ on a
  Chebyshev polynomial of degree K = 12..19 in 1/D (arb 256 bits not needed; mpmath 60 digits), weights 1/err, abscissa X or F.
  X-true if χ²/dof(X) ≤ 0.5 χ²/dof(F) at every K and χ²/dof(X) ≤ 4; F-true if the reverse.
- P5 (pinned rows, delta_pinned_qd.csv): not a discriminating test (8 D, two pins): reported as undetermined unless P1's reading applies.

#### 0.3b Results of P3b, P2b, P4, and one more test before reading further

- P3b PASS: with Δ − δΔ the qd test gives rms(X)/rms(F) of 1e-3 to 1e-4 at k = 10..14, so the test sees either reading.
- P4 X-true for the direct rows D ≥ 250 (35 rows): χ²/dof 0.03-0.045 with the decimal, 2.4e5-2.8e6 with the double, K 12..19. This replicates #1218.
- P2b "X-true", but weak: 12 rows qualify and the sign test gives p = 0.039. It contradicts nothing yet, and the code reading (JSON `D` floats written by
  `scan_hp.py`, `hp/review/rv2_data.py:11`) would predict F-true for the dd rows. A better-powered test is needed before the dd rows are called either way.
- P2c (pass rule written now, before it runs): all dd rows of D 45-60.1 with |δΔ| ≥ 3e-18 whose two LOO errors are both below 1e-16 (degree 4, 10
  nearest neighbours). X-true if Σe_F² − Σe_X² > 0 and the two-sided sign test gives p ≤ 0.01 with at least 60 rows; F-true for the reverse; else
  undecided. Control: the same on Δ − δΔ must give X-true.

#### 0.3c Results of P2c and the kf21 test; one more test before reading further

- P2c on the dd rows (D 45-60.1, 129 rows used): F closer in 80, X closer in 49, p 0.008, "F-true", **but its control (Δ − δΔ) gave 62 : 66, p 0.79,
  "undecided"**, and Σe² differs by 2% only (3.82e-31 against 3.73e-31, the rows' own noise of about 1e-16 dominates). The control failed its rule, so
  the verdict is void: **the dd rows' D semantics are undetermined by these tests.** Code evidence only: `hp/anm_run.py:571` reads `mp.mpf(m["D_str"])` where a
  state has D_str and `mp.mpf(float(m["D"]))` where it does not (older states), and `scan_hp.py` records hold a JSON float D.
- kf21 rows (delta_kf21.csv, 56 D, 30 with |δΔ| ≥ 1e-17), same fit as P1: at k = 14 rms(X) 1.07e-17, rms(F) 1.3e-27: **F-true, as the qd rows.**
- Next (pass rule fixed now): the pinned rows of delta_all.csv (835 rows, D 67.77-73.27; their err carries the freezing cut, a smooth
  function of D, so local scatter can be much smaller than err). Same LOO test as P2c on Δ's parts (degree 4, 10 nearest neighbours, rows with |δΔ| ≥ 3e-18 and both
  |e| < 1e-16, at least 60 rows used): F-true or X-true when Σe² differs in that direction and p ≤ 0.01; the control Δ − δΔ must come out X-true and Δ + δΔ
  F-true, or the verdict is void.
