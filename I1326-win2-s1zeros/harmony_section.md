**The third zero of S₁ against the solves (#1326).** S₁, with every harmonic, has a real zero where the third echoing
solution was solved (numerical evidence, conditional on Conjecture 1). σ₀…σ₂₂ were computed at ω/ω∞ = 1.18, 1.19 and
1.20 (K 45, J 1250, 1280 bits; raw `I1326-win2-s1z/`).

| | ω/ω∞ | A | x = A² |
|---|---|---|---|
| S₁, 23 coefficients | 1.18690 ± 0.00082 | 4.3651 ± 0.0021 | 19.054 ± 0.018 |
| the solves' D = ∞ limit | 1.186670 | 4.365166 | 19.0547 |
| 7 harmonics (Z1) | 1.185592 | 4.359122 | 19.0019 |

- **The plain sums decide nothing.** #203's quadratic Hermite–Padé sums give Im x₁ with a half-range of 0.45 at ω/ω∞ =
  1.19 with 23 coefficients. Their medians cross at 1.1835, but not all shifts by the half-ranges cross.
- **Differential approximants** (Guttmann and Joyce 1972) continue F in their place, second order, with #203's other
  rules (`solver/independent_second_zero/third_zero.py --method da`). Their half-range in Im x₁ is 0.010.
- **The estimator was changed after the plain result was known**, at 17 coefficients. It was then tested on planted
  families only, before it read data: #203's Kummer family, the arc family of #214, and the arc family made non-D-finite
  (F → 0.95 F/(1 − 0.05 F)). With the Kummer and arc families refitted to the 23 coefficients, all three place a zero
  planted at 1.187 within 1.7×10⁻⁴, on ten seeds at 10⁻¹² noise, and none shows a crossing when it is planted at 1.23.
  A zero shifted by 0.005 fails. Noise of 10⁻⁶ fails too, on the Kummer family by one seed of three only.
- **With the number of coefficients** the crossing is 1.1852 ± 0.0022 (20), 1.1856 ± 0.0025 (21), 1.1870 ± 0.0016 (22)
  and 1.1869 ± 0.0008 (23). Below 20 the ± is not defined. Each ± is over approximant choices, not an error bound.
- **The fourth zero** (x ≈ 24.4, ω/ω∞ ≈ 1.27) is out of reach of these data. On the stored nodes near 1.10 only 3 to 17
  of 52 plain sums are admitted, and their median depends on the start. A planted fourth zero needs nodes 1.26, 1.27,
  1.28 and 35 coefficients (K 69) with the plain sums. Differential approximants were not tried on it.

![The third zero of S₁ against the frequency](../solver/independent_second_zero/third_zero.svg)
