# PR 7 (predict, hermite, predict_q, tangent, tangent_q on multisolver's predict): predictions, written before the run

- `predict_check.py --threads=4`: exit 0.
  - lagrange, hermite: rust within 1 ulp (u |E|) of the exact mpmath value, worst error over bound at most 1; py within
    its rounding count (worst ratio well below 1, typically 0.05-0.3).
  - lagrange_q: rust within 16 2^-208 S, py within 12 u S (its f64 weights).
  - tangent (D 4, M 48) and tangent_q (D 72.8, M 32): the central differences' error against rust falls by 4.00 +- 0.01
    from h = 1e-4 to 5e-5, e(1e-4) about 1e-9 to 1e-8 relative; refine 1 moves the dd tangent by 1e-20 or less.
- `--mutate=ulp --cases=lagrange,hermite,lagrange_q`: exit 1, the rust value off by about 1e-13 relative.
- `--mutate=kappa --cases=tangent,tangent_q`: exit 1, the ratio near 1 (rust's dF/dD wrong in the horizon rows).
- Cost: mpmath over 1921 components for the predictors (seconds to a minute), one newton_q at M 32; minutes.
