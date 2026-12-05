# I1192 plan 2: two more nodes for the verdict on the 2e-15 constant (written 06:41 UTC 5 Dec, before any of these runs)

t5's request (hc, after report 1): (1) the lowest frozen row, (2) D ~47 where c13 changes sign. If (1) exceeds 2e-15, find the D where
|c13| crosses 2e-15 (one or two more nodes) and report which rows' err is too small. Change no err before t5 answers. Report the full
table with the verdict on the constant, by measured nodes.

## Premises, checked in hp/data/delta_all.csv (rows by run)

- up6 (D 26.90 to 35.20, 149 rows) is solved without the freeze; up7 (D 35.353229 to 45.34, 106 rows) is the first run with kfreeze 13
  (notes/ERR_SCATTER.md U4: "the step is the freezing cut ... from D 35.35"). Rows with err 2e-15 (check) start at D 35.024756 (up6's last
  rows carry it, with no cut to cover).
- The stored dd states are one per integer D (53 files); the dd rows have no state of their own. There is no state at D 35.353229.
  The lowest frozen state is up7_D36.0732 (D 36.073229, kc 420). Node A uses it. The row at D 35.353229 lies 0.72 below it and is read
  from the nodes, not measured.
- Node B: up8_D47.0082 (D 47.008218, kc 420).
- Inputs copied to inputs/ (sha256 first 16): up7_D36.0732 fa793d7a8c3239fe, up8_D47.0082 50f3975712fc4239, and for the conditional
  crossing nodes up7_D38.0204 da8adee94a4f67af, up7_D39.0019 29a7f8915e21f58b.

## Method

The chain of plan 1, unchanged (chain.sh NODE FILE: kf 13 -> 17 -> 21 -> no cut, every stage from the previous polish, B0 per stage).
c13 = Delta(kf 13) - Delta(no cut). Nodes D36 and D47 are added to hp/freezing_cut_dd.py's NODES with the predictions below. Plants and
the route check stay at D 40 (plan 1); the new nodes reuse them.

## Predictions

Model: |c13| exponential in D through D 25 (4.38793e-14, a no-cut row polished at kf 13) and D 40 (1.55709e-15), rate 0.2235 per D. Its
basis is weak (two nodes, D 25's series fails B2) and it is a guess, not a fit. The independent prior is ERR_SCATTER U4, an up6-to-up7 step of
6.24e-15 at D 35.35 (a joint fit, sign not stated there).

| node | D | model | prediction | a miss is |
|---|---|---|---|---|
| A, up7_D36.0732 | 36.073229 | -3.76e-15 | c13 between -2.3e-15 and -6.0e-15 (negative, as at D 25 and 40); the row at D 35.353 then reads -4.4e-15 by the model, the U4 step scaled to D 36.07 by the same rate is 5.3e-15 | outside that band, or positive |
| B, up8_D47.0082 | 47.008218 | -2.7e-16 (the straight line between the D 40 and D 55 nodes) | \|c13\| < 1.0e-15 (the sign-change zone) | \|c13\| >= 1.0e-15 |
| crossing nodes, only if A has \|c13\| > 2e-15: D 38.0204 | 38.020417 | -2.43e-15 | \|c13\| between 2.0e-15 and 3.0e-15 | outside |
| crossing nodes: D 39.0019 | 39.001863 | -1.95e-15 | \|c13\| between 1.5e-15 and 2.4e-15 | outside |

The model puts the crossing of \|c13\| = 2e-15 at D 38.90. B2 (|c21| <= 1e-22): expected to hold at D 47 (the trend at D 55 to 60 is 7e-25
to 3e-24) and to fail at D 36 (D 25 has 1.2e-20, D 40 has 7.4e-23); a failed B2 is reported, it does not change the bar and it does not
change c13 (c13 is measured against its own converged no-cut polish, B0).

## Verdict rule (written now)

The stored row of a node is on the kf 13 system when B1 holds (|shift13| <= 1e-16). Its offset from the no-cut value is
c13 - shift13, and the constant 2e-15 covers the node iff |c13 - shift13| <= 2e-15. "Covers the frozen range" needs every node of D 35.35 to 61.03 inside the bar and the low end settled:

- Node A inside 2e-15: the constant covers the low end, no crossing run.
- Node A outside: the constant does not cover the rows from D 35.353229 up to the crossing. The rows' count comes from delta_all.csv
  (rows with D in [35.353229, D_cross), freezing_cut_dd.rows_in: 6 below D 36.073, 22 below 38.0204, 34 below 38.9, 35 below 39.0019,
  48 below 40.02). Correction at 06:43 UTC: the first version of this line gave 13, 29, 41, 43, 55: it counted the 7 up6 rows of
  D 35.02 to 35.20, which carry the constant but are unfrozen. The selftest's row-count control found it.
- Between two nodes both inside the bar, the cut is assumed not to leave it: an assumption, not a measurement (the piecewise-linear
  c13 failed B5 leave-one-out at D 40 and 55). Node B tests it at the sign change.
- The error bar of each node is a difference of two converged polishes (B0, with the plant and route bounds of plan 1 at D 40); the
  count of rows below the crossing carries the uncertainty of the crossing's D (between its bracketing nodes), an estimator range, not
  an enclosure.

## Cost and order

Two chains of four stages, about 25 min each at 2 threads; started by sched.sh list2.txt as slots free after the plan-1 jobs (the
first scheduler has launched its last line). The crossing nodes only after A's result.

## Addendum at 07:27 UTC 5 Dec: nodes A and B done, crossing nodes started (written before the D 38 and D 39 runs)

| node | measured c13 | predicted | verdict |
|---|---|---|---|
| A, D 36.0732 | -5.3092e-15 | between -2.3e-15 and -6.0e-15 | inside the band; the offset of the stored row, -5.3092e-15, exceeds 2e-15: not covered |
| B, D 47.0082 | +7.4061e-16 | \|c13\| < 1.0e-15 | inside the band; covered |

A exceeds 2e-15, so the crossing nodes run. The model of the first paragraph (rate 0.2235 per D from D 25 and D 40) gave -3.76e-15 at
D 36.07: the measured value is 1.41 times larger, so the model's crossing (D 38.90) is too early. Refit through the two measured
nodes D 36.0732 and D 40.0201 only: rate ln(5.3092/1.5571)/3.9469 = 0.3108 per D, |c13| = 2e-15 at D 39.21, 2.9e-15 at D 38.0204 and
2.1e-15 at D 39.0019. A guess from two points, not a fit. The pass bands stay those written above (D 38.0204: |c13| 2.0e-15 to
3.0e-15, negative; D 39.0019: 1.5e-15 to 2.4e-15, negative); a node outside its band is a miss.

Reading of the result, fixed now: if the offset at D 39.0019 exceeds 2e-15 the crossing lies between D 39.0019 and D 40.0201, and the
rows with a too small err number at least 35 and at most 48 (rows with the constant err in [35.353229, D 39.0019) and
[35.353229, D 40.0201)). If it is inside 2e-15, the crossing lies between D 38.0204 and D 39.0019, and the count is between 22 and 35.
There is no stored state between the integer-D files, so no third node unless t5 asks. Below D 36.0732 the offset is not measured;
the same two-node rate puts it at 6.6e-15 at D 35.353, a prediction, not a measurement.
