# Forecast (written 2026-12-23 before the first label/flow runs; blind to 17.6 and the code)

Label run (Lemma L', real segment z1 = 0.0005 -> u* = 0.00919681, ~470 panels of dU = 4):
- time 5-15 min on one process.
- eps_flow = ||H1 - I|| + ||H1|| eps1 + ||H2 s|| about 0.080 (range 0.070-0.090): ||H1 - I|| about 0.06
  (the double-precision label variation of the review, 0.0600 at 0.0091), ||H1|| eps1 about 0.020 (eps1 = 0.0189 from
  the stored gamma sups), ||H2 s|| below 1e-5. My enclosure should be tight (radius below 1e-6), so the record's 0.0857 is
  expected to be about 0.005 above mine (the record's own ball radius is 4.6e-3).
- Perturbation (tube + p-box + series remainder) below 1e-5 in the norm.

Flow run (Theorem F', ray z0 = 0.002 -> r1 = 0.008695 then spiral c = 0.03 to u*): ~150 panels, 10-20 min.
- x_Phi sum at the end between 856 (the review's true flow) and 34800 (twice the record 17405).
  Forecast 8000 (range 2000-20000): cumulative |product| keeps cancellation the per-panel |T| of the record loses.
- x_P at the end about 3-4 (start data 3.04 plus little); x_C about 10.

# Scoring (2026-12-23, after the runs)

| item | forecast | result | verdict |
|---|---|---|---|
| label time | 5-15 min | 3.1 min (185 s) | faster than the forecast: miss |
| eps_flow | about 0.080 (0.070-0.090) | 0.07888 | in range |
| ||H1 - I|| | about 0.06 | 0.05897 | hit |
| ||H1|| eps1 | about 0.020 | 0.0199 | hit |
| ||H2 s|| | below 1e-5 | 1.4e-5 | miss (factor 1.4) |
| perturbation (norm) | below 1e-5 | 1.4e-6 | hit |
| flow time | 10-20 min | 5.3 min | faster: miss |
| flow sum | 8000 (2000-20000), in [856, 34800] | 13791.5 | in range |
| x_P at the end | about 3-4 | 11.5 | miss (worst-phase forcing adds 7) |
| x_C at the end | about 10 | 7.0 | same order |
The first flow runs failed twice before these numbers (a series iteration that doubled the ball radius per pass, and a
norm-product perturbation bound of 1.5e12); both were found by the checks and fixed before the runs above.
