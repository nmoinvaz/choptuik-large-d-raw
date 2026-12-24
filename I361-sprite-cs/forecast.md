# Forecast (written before the runs, 2026-12-24 05:31 UTC)

Run A: chain M = 9, 11, .., 21 at D = infinity, J = 20+M .. up to 90 by 2, Delta stable to 1e-12 over two steps.
Expect: Newton converges at every stage (as for M = 1..7); Delta(M) differences fall by about 15-20x per step of 2
until the float64 floor (about 1e-13 in Delta) at M about 15; 5-10 minutes per M. Total under 1 hour.
Could fail: harmonics >= 13 at J small may not converge from the extrapolated start (first stage).

# Forecast for the down-scan in D (written 2026-12-24 05:58 UTC, before the J = 46 and 62 rows were read)

Seen so far: at J = 30 the error of Delta grows fast below D = 100 (5e-4 at D = 65), so J has to rise as D falls.
Reasoning: at finite n the factor 1 + eps (2j+1) in the first series line stops the factorial growth of a general
solution at a ratio of about n/2 per order, while the selected series grows with ratio 1/R_xi^2 ~ 14 (D = infinity,
M = 21, from the coefficients). The tail condition a_(J+1) = 0 only selects while n/2 is well above 14.
Forecast: Delta stable to 1e-6 in J down to D about 30-40 with J up to 100; below that the J-error stops falling and
Newton fails or Delta keeps drifting. The radius is not the limit: R_x = sqrt(n) R_xi stays above the light cone (x = 1)
down to n about 14, D about 16.
