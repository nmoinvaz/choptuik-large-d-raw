# I1206-mac-walk: form P scored at the rows it never saw (the low-D walk and the rows added since its fit)

Machine: the coordinator's Mac (Apple M5, 32 GB, macOS 27.0.1; one process at nice 10). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1206. python-flint 0.9.0, FLINT 3.6.0, 256 bits.

Code: branch `formula/i1206-walk-score` of the code repository (from main 6e079bc2): `hp/formula_cut_score.py` writes
`hp/data/formula_cut_score.csv`, and `hp/plot_formula_cut_score.py` draws `hp/data/formula_cut_score.svg`. The tables
are main 6e079bc2's. The script is commit 7c1a4705 of that branch. `logs/score.out`, `logs/verify.out` and
`logs/verify_mutate_cell.out` ran it; the controls C0 and C1 ran its first version (6f9872726), whose step 0 and scoring
lines are the same. 7c1a4705 also fills `sd_fit` (P's formal sd) at the R, I and H rows and counts them against it; no
other column changed. The script reads two raw files, `I1206-dh610/step1/tilted_points_a7.csv` (P's tilted rows) and
`I1206-dh610/a10/real/real_P.json` (A10's solve values at D 3.020 to 3.030), from `--raw`.

- `criteria.md`: the scoring rule, pushed at f0bd37eac (2026-12-17 01:33:46 UTC) before P was evaluated at any new row.
  Its first line says 01:35, a time written ahead of the commit rather than read from the clock; the commit time is the
  record.
- `logs/c0_mutate_coef.out`: control C0, c₀ moved by 1e-30. Step 0 fails and the script exits 1. criteria.md named R1
  as the check that fails; R1 passes, since Δ∞ is compared to 25 digits, which a 1e-30 move does not reach. R3 fails
  (max |r|/σ and χ²/dof at K 56, χ²/dof at K 48).
- `logs/score.out`: the run (exit 0). Step 0 reproduces every stored number exactly: Δ∞, Δ(3), max |r|/σ and χ²/dof over
  the 1411 rows, the six lowD misses and (context) the six sd_fit, for both files.
- `logs/c1_mutate_shift20.out`: control C1 (exit 1). The X row with the smallest |z_M|, D 3.026 (z_M −0.22, inside),
  moved by 20 s scores −20.2, a miss.
- `logs/verify.out`: `--verify` (exit 0): the 167 rows of the committed CSV rebuilt equal cell by cell.
- `logs/verify_mutate_cell.out`: `--verify --mutate=cell`, one stored cell changed; it must exit 1.
- `formula_cut_score.csv`, `formula_cut_score.svg`: copies of the branch's `hp/data` files (5623d388), for the issue
  post. The top panel is |P − Δ| at the tilted rows against s; the bottom one is |P − Δ| / P's formal sd at the H and I
  rows. Each series is labeled at its line's end or beside its last mark.

## Result

Headline verdicts (z_M on tilted rows, z_err on dd and direct rows; inside |z| ≤ 1, near miss ≤ 3, miss above):

| class | rows | D | inside | near miss | miss |
|---|---|---|---|---|---|
| X, below P's lowest fitted D (extrapolation) | 82 | 3.00915625–3.030 | 3 | 4 | 75 |
| R, re-solves at a fitted D | 2 | 3.031, 3.04 | 1 | 1 | 0 |
| I, new direct rows (interpolation) | 31 | 166–215.13125 | 30 | 1 | 0 |
| H, dd rows re-solved at higher M | 52 | 3.04315–8.2 | 0 | 4 | 48 |

- Every X row at D ≤ 3.020 misses (75 of 75); the 58 walk rows (D 3.00915625 to 3.0109375) miss by 19.3 to 28.6 s,
  with P − Δ from −3.2e-5 to −8.9e-5. P lies below the solve at 81 of the 82 X rows.
- With the no-growth scale (3.447e-7 at every D) 69 of the 76 one-M X rows miss.
- P's own K56 − K48 spread has the sign of the miss and 0.57 to 0.77 of its size at D ≤ 3.020, so the misses lie
  within A10's three spreads. P's formal sd is 4.4 to 6.9 times the miss there (|P − Δ| / sd at most 0.23 over every X
  row). By P's own error measures the rows are inside; against the rows' M error they are not.
- Score 1 (each row's own err): the one-M tilted rows' err is convergence only (3e-32 to 1e-15), and all 76 miss, by
  2.8e8 to 5.3e25 err.
- R: D 3.04's near miss (z_M −2.43) is against s(3.04) 7.1e-11, where the law is unchecked (criteria.md).
- I: max |P − Δ| 5.2e-21; the one near miss is D 176 at 1.003 err.
- H: P misses the M 512 rows at D 3.04315–3.04375 by 3.0e-12 to 4.8e-12 (4 to 5.2 err, dM), and the rows at D 4.25 to
  5.25 by 1.4e-13 to 1.4e-12, where it was fitted to M 64 values with σ 4e-12 to 5.2e-9. Its 1e-15 σ floor was the fit's
  stated limit there.
- Against P's formal sd (sqrt(tᵀN⁻¹t) under the fit's σ; context, not a verdict): all 52 H rows are within 1 sd, the
  largest 0.73 at D 3.1125: P's misses on err at these rows lie within its own error bars, which rest on the lower-M
  values' σ (up to 5.2e-9 at D 4.25). 28 of the 31 I rows are within 1 sd; the M 64 rows at D 166, 167 and 176 are 57,
  57 and 63.5 sd from P (4.4e-21 to 5.2e-21), each 0.99 to 1.00 of its own err (ladder err_sum, which includes
  cross-checks).
- Reader: P's reader took the dd and tilted rows' D at the decimal of their strings, while those rows were solved at the
  double (AGENTS.md, Stored D). Moving to the double changes P by up to 0.73 of the row's σ (D 3.1125, σ 1e-15).
