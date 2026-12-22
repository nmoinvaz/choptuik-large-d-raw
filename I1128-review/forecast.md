# forecast.md (2026-12-22 03:58 UTC), written before the weighted sizes at D 32000 were read

Source: `slaving_review.py --part=map --Ds=250,1000,4000 --forecast_out=forecast.json`, a power law in n fitted to D 250,
1000 and 4000 for each quantity, evaluated at n = 31998 (forecast.json). What was already visible for D 32000 before this:
SLAVING_BOUND.md's table of max|p1| (0.0144, i.e. 2.58 after the factor sqrt(n)); no other weighted quantity.

| quantity (after its n-power) | forecast at D 32000 | pass if within |
|---|---|---|
| p1 sqrt(n) | 2.549 | 10% |
| sup \|p\|/x sqrt(n) | 2.553 | 10% |
| sup \|m\|/x sqrt(n) | 2.558 | 10% |
| sup \|c - c0\|/x^2 n | 6.674 | 10% |
| sup \|x d_x(p/x)\| n^(3/2) | 42.03 | 10% |
| sup \|x d_x(m/x)\| n^(3/2) | 34.08 | 10% |
| (1-x^2)\|x p_x\|/\|p\| at x = 0.7 | 0.5162 | 10% |
| (1-x^2)\|x m_x\|/\|m\| at x = 0.7 | 0.5179 | 10% |
| \|m_h\| sqrt(n) | 2.631 | 10% |

Expected: all within 10%, most within 3%. The weakest forecast is the x-derivative at n^(3/2) (three points, 3% drift).
Run time of the D 32000 weighted check: under 1 minute. band0_s.py at D 1000: a few minutes.

## Scored (04:0x UTC)

Result (D 32000, from `map_none.log`): p1 sqrt(n) 2.5785 (forecast 2.549, +1.2%), sup|p|/x 2.5785 (+1.0%), sup|m|/x 2.5784
(+0.8%), sup|c-c0|/x^2 n 6.6468 (-0.4%), sup|x d_x(p/x)| n^1.5 41.46 (-1.4%), same for m 33.26 (-2.4%), (1-x^2)|x p_x|/|p|
0.5002 (-3.1%), same for m 0.5001 (-3.4%), |m_h| sqrt(n) 2.5776 (-2.0%). All within 10%: met. The expectation "most within
3%" was met for seven of nine (the two horizon logarithmic derivatives missed it by 0.1 to 0.4 points).
Run times: weighted check under 1 minute (met); band0_s.py at D 1000: 5 min (the forecast said a few minutes; met).
