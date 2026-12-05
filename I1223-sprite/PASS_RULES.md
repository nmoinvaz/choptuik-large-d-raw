## Pass rules (written before any fit was run on the real data)

Written at 2026-12-05 18:23 UTC. State of my knowledge when I wrote them, stated so nobody has to guess: I had read #1146's
comments and `I1146-mac`'s CSVs, so I had seen the D 10000, 20000 and 50000 shifts as numbers. I had run no fit and no model on them.
The hindcast is therefore not blind to the data. It is blind to my fits: the choices below are fixed first.

### Quantity and bar

- **Shift** s_n(D) (n = 15, 17, 19, 21, 23, M 48 tail) = taken + pending − carried, the definition of #1146's
  `release_shifts.py`: taken = Δ after n's last accepted step − Δ before n (the 40-digit strings, `Decimal`); pending = the
  untaken `dDelta_full` of n's closing record (`done` or `ddelta_floor`); carried = the previous harmonic's pending. It is a
  first-order estimate of what n moves Δ by, not an observed Δ move, whenever pending ≠ 0.
- **D** is parsed from the log's `D <value>,` token as `Fraction(Decimal(s))`.
- **Bar** B = 2.1e-25 (the lowest planted bar of `I1098-mac-a/far_calib` x24b, the figure #1146's stop rule used; D 50000's
  ladder record has err_sum 2.1979e-25 and err_resid 2.1152e-25). **Threshold θ = 0.01 B = 2.1e-27.**
  Sensitivity, reported not voted: B = 2.1979e-25 (D 50000's record), 4.5e-25 (loosest planted bar).

### Fit choices (fixed; a harmonic's training set T_n = the training D's where its stage has closed)

| id | name | prediction at D* |
|---|---|---|
| F1 | pl_all | ln\|s\| = a + p ln D by least squares over all of T_n (exact with 2 points); sign of s at the largest training D |
| F2 | pl_last2 | the same through the two largest-D points of T_n |
| F3 | node_all | s = A w(D), w(D) = Π_j (x − x_j), x = 1/(D−2), x_j = 1/(D_j−2), D_j = 4628, 5555, 6666, 8000 (the patch's nodes, #1146's model); A = Σ s_i w_i / Σ w_i² |
| F4 | node_last | the same with A = s/w at the largest-D point of T_n |
| F5 | ratio_chain | s_15 from F1; for n ≥ 17: ρ_n(D) = \|s_n / s_(n−2)\| at each D where both exist, ln ρ linear in ln D (constant with 1 point), \|s_n\| = ρ_n(D*) \|s_(n−2)^pred\| (this choice's own previous prediction); sign as F1 |
| F6 | floor_max | n ≥ 19 only: \|s\| = max over m ∈ {19, 21, 23} of \|s_m\| at the largest training D (a floor that does not move with D); sign as F1 |

Central prediction = the median of the defined choices' \|s\| (in log); spread = min and max over the defined choices. The spread is a
**spread over fit choices**, not an error bar.

### Checks and pass rules

**C1 Reader.** My own parser (`shifts.py`, no code from `release_shifts.py`) reproduces the `shift` column of
`I1146-mac/far_shifts.csv`, `I1146-mac/live_0303c/far_shifts_D50000_0303c.csv` and `I1161-mm5/far_shifts_D32000.csv` at every
M 48 row (h13–h23), relative difference ≤ 2e-6 (the CSV keeps 7 digits). PASS if all rows. Control `--mutate=carried` (drop the
carried term): must FAIL at ≥ 1 row.

**C2 Planted truth** (`predict.py planted`, the same `predict()` and scoring code as the real run; the tables have the real
D and n grid). Truths: P1 s_n = C r^((n−15)/2) (D/D0)^(p0 + q (n−15)/2), C = −7e-25, D0 = 50000, r = 0.03, p0 = 1.2, q = 0.1;
P2 s_n = A_n w(D), A_n = −7e-25/w(50000) · r^((n−15)/2); P3 P1 for n ≤ 17 and a D-independent floor 3e-30 (sign alternating) for n ≥ 19.
The matching choices must recover the held-out and the D 100000 value to relative 1e-9, noise-free: P1 → F1, F2, F5;
P2 → F3, F4; P3 → F6 at n ≥ 19. With multiplicative lognormal noise σ = 3% on every training value (200 seeds, seed 20261205),
the 90th percentile of |pred/truth − 1| of the matching choices at D 100000 must be ≤ 0.30. The planted stop harmonic must equal the closed form
(the first n whose planted |s| at D* is below θ, solved from the formula, not from the tables). PASS if all hold.
Controls: `--mutate=sign` (flip one training value of P1) and `--mutate=wrong` (P1's held-out truth ×1.01) must FAIL the 1e-9 recovery;
planted P4 (P1 for n ≤ 17, and an anomalous s_19 = 0.2 B at the held-out D only) must give hindcast verdict NOT SAFE; planted P5 (P1 with r = 1e-4) must give SAFE.

**C3 Hindcast D 50000** from D 10000, 20000, 32000 (h15, h17: three points; h19–h23: D 10000, 20000, because D 32000 has not closed h19).
Score: miss_n = |s_pred − s_act| / B (signed values), per choice and for the central prediction.
- V1 (the issue's wording): central miss_n < 0.01 for every n = 15 … 23.
- V2 (decision form): n* = the first n with |central pred| < θ; PASS if every m ≥ n* in D 50000's record has |s_m^act| < θ.
- V3 (spread): V2 for each choice; report the count that pass.
- **Verdict SAFE iff V1 and V2 both pass for every n; otherwise NOT SAFE, with the failing harmonics named.** V3 is reported,
  not voted.
Supporting hindcast (not in the verdict): D 32000's h15 and h17 from D 10000 and 20000, same scoring.
Control `--mutate=drop_last`: dropping D 32000 from the training set must change the central h15 prediction by > 1%
(the check is sensitive to its last point). FAIL if it does not.

**C4 Prediction at D 100000** from D 10000, 20000, 32000, 50000 (h19–h23 from D 10000, 20000, 50000), h15–h23: central, spread over choices,
and n* per choice. State the harmonic where the rule stops under the central prediction and under every choice. The statement carries C3's
verdict: a stop from a rule that failed its hindcast is reported as such.

**#1146's rule (b) at the largest D** is read, not re-run: the report says whether the same data point (D 50000's h19, fall 0.826 against 5e-5 and 4e-4 at the lower D)
breaks this test too. The answer is by comparison with C3's result at h19, written as it comes.
