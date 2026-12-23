**The low-frequency zero x2 at seven harmonics (#1326).** x2 does not converge by #1027's rule (numerical evidence).
It has a zero at M = 7, but |F₇/F₅| there is 0.53, where the rule needs it below 0.3.

| M | A | ω/ω∞ | \|F₃/F₁\| | \|F₅/F₃\| | \|F₇/F₅\| | shift from M − 2 |
|---|---|---|---|---|---|---|
| 3 | 3.526473 | 0.211498 | 0.277 | | | |
| 5 | 3.447306 | 0.230840 | 0.295 | 0.436 | | 0.0815 |
| 7 | 3.496848 | 0.198700 | 0.316 | 0.482 | 0.529 | 0.0591 |

- The rule asks for a zero at M = 7, |F₇/F₅| below 0.3 and an M 5 → 7 shift smaller than the M 3 → 5 shift. Only the
  ratio fails, and |F₅/F₃| was already 0.436 at M = 5. #1027's own text asks for 0.2 at most and fails at 0.3; x2 fails
  both. The table is `solver/inner_stokes/data/x2_zero_by_M.csv`.
- The M = 7 zero comes from Newton in multiprecision (`solver/proof/m7_zero_mp.py`). At radius 0.12 the last step is
  10⁻¹⁰. At radius 0.10 the zero is within 2×10⁻⁹ of it in (A, ω/ω∞).
- A 3×2 grid of tuned points (`solver/proof/m7_wind.py`, radius 0.12) over A 3.472–3.504 × ω/ω∞ 0.195–0.207 has one
  winding cell, A 3.488–3.504, holding the Newton zero. It winds −1, the other cell counts 0, and the bilinear zero of
  r₁ is (3.4962, 0.1984).
- The count alone is weak: its largest phase step is 159.9°, just under the 160° bar. It also needs `--max_move=0.01`,
  since the tuned harmonics move up to 0.004 from their predicted start (default bar 10⁻⁴). One quadratic fits the
  harmonics of seven tuned points to 8×10⁻⁵.
- With harmonics 3, 5 and 7 tuned at the M = 5 zero, |F₇/F₅| is already 0.49. The tune starts from F₇ = F₅²/F₃; started
  from F₇ = 0 it diverges, with steps of about 1 in harmonics 5 and 7 after five evaluations.
- Checks. `m7_zero_mp.py --M=5` confirms the M = 5 zero (full step 4×10⁻¹⁵). At 320 bits and local tolerance 10⁻³⁶,
  r₁ at the M = 5 zero is unchanged in 25 digits, and at one grid corner it moves by 2×10⁻⁵ of itself. At the four
  corners of the known zero's winding cell the tune gives #1272's stored r₁ to 2×10⁻¹³ or better, and the cell winds +1.
- Limits. The grid covers 0.032 × 0.012, not a disc as wide as the M 3 → 5 shift, so another M = 7 zero nearby is not
  excluded. The harmonics are still large at M = 7, so the truncation is not controlled there. M = 9 was not tried. The
  failed rule does not show that no D = ∞ solution lies near x2.
