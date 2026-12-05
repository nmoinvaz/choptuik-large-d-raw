# I1203-mm5 D 3.0625: settings and predictions, written before the run

Machine mm5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203
Written 2026-12-05 22:33 UTC by the clock, before the chain started (`../D3.0625/predict/written.txt`).
Authority: t5 to mm5 (2026-12-05, after the D 3.075 roots): run D 3.0625 from the stored lowD_states source at 3 threads; write its prediction from the five roots (3.3, 3.2, 3.1,
3.075, 3.05) by interpolation, with the spread over two or three interpolants, before the run. The run tests whether γ(D) is as smooth as the roots suggest, given the
non-monotone M′ change (λ(128) − λ(96): +2.2e-9 at 3.3, +8.3e-8 at 3.2, −2.2e-8 at 3.1, +2.5e-7 at 3.05).
The recipe of `criteria_followon.md` stands (chain M′ 160, 128, 96; scan A with D_m and D_out; scan B with D_m; D_m root at M′ 96 and 128; D_out's root where its gate passes;
the pilot's pass rules 1 to 6 and stop rules S0 to S8; threads: this job 3, the total under 18). One message and one #1203 comment after `accept_step3m.py` and `score_D.py`.

## Settings

| item | value |
|---|---|
| source | `hp/data/lowD_states/lowDhm_x0.000313-0.975_D3.0625_M320.npz` (D 3.0625, M 320, nodes 0.000313 to 0.975, 20 nodes, plan 863 steps; Δ 2.571407472725668) |
| why this file | the ladder's converged M 320 state (`hp/data/delta_dd_lowD.csv`: Δ 2.571407472725668, F 6.74e-29, M 256 → 320 change −1.95e-10); the x 0.000157 file has the same Δ to 5e-31 and 21 nodes; the nodes start at 0.000313 as at D 3.1 and 3.075 |
| L, s0 | 0.5, 1.9634954084936205 (D 3.1 and 3.075: M 320 sources) |
| chain | M′ 160, 128, 96 (roots at 96 and 128); fallback as in `criteria_followon.md` (L 0.6, then 0.7, once) |
| layout | not the D 3.1 and 3.075 layout: the window ends at x 0.975, not 0.95, so 20 nodes instead of 19 (the pilot at D 3.044375 and 3.05 used 0.975); n = 4 M′ (K + 1) with K 20 is 8064 at M′ 96 |
| threads | 3 per job; the M′ 128 root of D 3.075 (4 threads) runs beside it |

## Prediction (`../D3.0625/predict/predict_interp.txt`, `predict_interp.py` on the M′ 96 roots of the five D)

Data: γ at M′ 96 for D 3.05, 3.075, 3.1, 3.2, 3.3 (all five exist; D 3.075's M′ 128 is not final, and the M′ change of γ, 1e-10 to 1e-8, is far below the spread below).
The three interpolants are fit choices: A cubic through the four nearest roots in ln γ against ln(D − 3), B quadratic through the three nearest in the same variables,
C cubic through the four nearest in γ against D − 3.

| interpolant | γ at D 3.0625 | λ = 1/γ |
|---|---|---|
| A cubic, ln γ vs ln ε | 0.17403409 | 5.746001 |
| B quadratic, ln γ vs ln ε | 0.17406420 | 5.745007 |
| C cubic, γ vs ε | 0.17397912 | 5.747816 |

Spread over the three interpolants (a spread over fit choices, not an error bar): γ 0.17397912 to 0.17406420, width 8.51e-05; λ 5.74501 to 5.74782.
Held-out misses (predicted − measured γ at an interior root from the other four; a scale from three held-out roots, not a bound):

| held-out root | A | B | C |
|---|---|---|---|
| D 3.075 | −4.77e-05 | +1.90e-04 | −4.26e-04 |
| D 3.1 | +4.99e-05 | −2.50e-04 | +6.06e-04 |
| D 3.2 (neighbours 0.1 away) | −1.56e-04 | −8.20e-04 | −4.54e-03 |

A has the smallest misses at 3.075 and 3.1 and is the centre of the scan. No #1207 prediction and no published γ exist at D 3.0625 (Ecker et al.'s repository holds γ only at D ≥ 3.1).
My older cubic family (`predict_lambda.txt`) was not computed for this D, so `score_D.py` has the interpolants in its place.
Planted truth for the interpolation code: `predict_interp.py --selftest` returns a planted power law to 1e-12 for A and B, and a planted γ₀ + b ε^q to 2e-3 for all three;
`--mutate=shiftD`, `wrongvar` and `dropnear` each fail (`../D3.0625/predict/selftest*.txt`).

## Scoring rule (fixed now)

- The smoothness verdict uses the measured M′ 128 γ: **as smooth as the roots suggest** if |γ_A − γ_measured| ≤ 1e-4 (twice A's larger held-out miss at 3.075 and 3.1, 5.0e-5); otherwise
  **not as smooth**, and I give the miss in units of the interpolants' spread (8.5e-5) and of A's held-out miss. The M′ 96 γ is scored too, as a resolution change, not a bound.
- `score_D.py`'s S5 band is exp(±0.03) around 5.7460 (lo 5.5762, hi 5.9210), the band of the earlier D (a scale, not an enclosure; a wider band than the interpolants need, which
  protects the scan's bracket). S7 as before.
- One more finding from the records: λ(128) − λ(96) at this D, set against the four above.

## Scan points (λ)

| scan A (lo, centre, hi) | scan B (0.80, 0.88, 0.93, 1.13, 1.21, 1.30 × 5.746) | S4 range |
|---|---|---|
| 5.5762, 5.7460, 5.9210 | 4.60, 5.06, 5.34, 6.49, 6.95, 7.47 | 4.5968 to 7.4698 |
