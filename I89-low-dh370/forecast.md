# Forecasts (written before the numbers they name; scored below each)

## F1, 2026-12-25 01:05 UTC: the high-power bound of the three ways, before any symbol is computed

Bound used: h = (1/(2J+3) + e) Op, Op = |c|^2/rho + d0 (|c||W| + rho|G|)/2 (nk_point.py, Lemma 7 of
proof/A_all_box_second.md), the same Op at J -> infinity gives e Op. "Closes" means h < 0.9; the next column
(p = J+1) is about 1.19 h (forecast_box4.md F5), so Z < 1 needs h < 0.84. Control: Op = 59.66 at D 200,
rho = 41/1024 (forecast_box4.md F5).

| way | what changes | Op at its best rho (or a) | lowest D, J = inf | lowest D, J = 120 |
|---|---|---|---|---|
| 1 | larger disc in u | 50 +- 8 at rho about 0.06 | 58 +- 6 | 80 +- 10 |
| 2 | disc in v = u/(u+a) | 55 +- 15 | 62 +- 10 | 85 +- 15 |
| 3a | |c^2| in place of |c|^2 | 0.8 of way 1, so 40 +- 8 | 48 +- 6 | 68 +- 10 |
| 3b | |c^(2m)|^(1/m), m = 2 to 8 (Gelfand) | 30 +- 8 | 40 +- 6 | 55 +- 10 |

3b is not a norm of the present Banach algebra: it is the norm of an equivalent weighted space. I expect it to
help the high powers and to cost a constant in Y0 and Z2, which have room (r_max/r_min of 1e2 at D 200).

## F2, 01:35 UTC: the table run (5 u states x 8 radii, then the v states), before it runs

Time: 10 +- 5 min on one process (phi about 10 s per radius). Result: Op_eff of way 1 varies by under 8% over D 40 to 200
(c barely moves), with its minimum at r 0.04 +- 0.005; way 3b (c^16) about 30 +- 3 at r 0.055 to 0.065. Way 2 at a = 0.06: minimum 50 +- 5
in the disc r 0.6 to 0.7 of the v states (the u-limited corner gave 43 at a = 0.10, which needs the a = 0.10 state, running).
Consequence forecast: no way gets a bound for the whole far space below 0.9 at D 60 and J 90 except 3b.

## F3, 01:40 UTC: M 33 centre at D 100 (conv.py from the M 13 state through M 21)

Time 15 +- 10 min (n = 4 K (J+1) = 6200 unknowns at M 33; dense Jacobian 300 MB). Result: converges (|R| < 1e-10) with the
same period as the M 13 state to 1e-9: Delta 1.745026484 +- 2e-9.

## Score of F1 and F2 (written ~01:47 UTC, from data/low_symbol.csv, low_symbol.py table; D 60, J 90)

F1's "Op" mixed two things (the closed form with d0 back, 231 at D 200, and the symbol); the scored quantity is the symbol's
Op_eff = norm/r, where the cert's bracket nc^2/rho + d0 back/(J+3) is 59.64 at D 200 against 59.66 stored.

| way | F1 predicted | measured Op_eff (best r) | in? |
|---|---|---|---|
| 1 | 50 +- 8 at r 0.06 | 54.8 at r 0.040 (57.4 at D 200) | in on size, out on r (the optimum is 0.04, the disc cannot grow) |
| 3a | 40 +- 8 | 48.1 at r 0.040 | out by 0.1 above the range |
| 3b (c^16) | 30 +- 8 | 30.9 at r 0.06 (floor sup |c|^2: 29.2) | in |
| 2 | 55 +- 15 | 41.8 at a 0.10, r 0.5 (52.5 at a 0.06; a 0.12 and 0.14 do not converge at J 90) | in (low end) |

Lowest D with h < 0.9 (J 90, J 120, J inf), from the same table (low_symbol_plot.py): way 1 93, 83, 63; way 3a 78, 71, 55;
way 3b 44, 42, 36; way 2 64, 59, 48. F1 predicted way 1 (J 120) 80 +- 10 (in), way 3a 68 +- 10 (out, 71 is in; 78 at J 90 is not
what F1 named), way 3b 55 +- 10 at J 120 (out: 42), way 2 85 +- 15 (out: 59). With h < 0.75 (the next column is 1.19 h at D 200)
the J 90 values are 123, 101, 55, 82. F2 time: the run took 3.4 min (predicted 10 +- 5: out, fast).

## F4, 01:47 UTC: nk_forecast.py at D 100 on the M 33 centre, J 84, M 33, Jc 90, Mc 33, M2 61, d1 28, dN 40, table 91,121,141

(F3 scored: the M 33 chain took 6 min 31 s for M 21 and M 33 together, predicted 15 +- 10 min: in on result, fast on time;
Delta 1.7450264844328 against table 1.745026484432: in.)
Time 40 +- 25 min, peak 3.5 +- 1.5 GB (D 200 at M 13, J 76 took 16 min and 0.93 GB; M 33 has 2.5 times the harmonics, the matrices
6 times the entries). Result: block 0.18 +- 0.05, next to the block 1.0 +- 0.2 (fails), high 0.94 +- 0.02 (fails; (1/171 + 1/98)
(56.2 + 2.5)), wide(M2 141) 0.9 +- 0.1. So D 100 does not close at J 84 with the present form.

## F5, 01:55 UTC: low_symbol.py columns (D 200, 100, 60, 40 at r 0.04 and 0.055, q 91, N 151, m 1..6)

Time 15 +- 8 min. Result: the exact l1 column at m = 1 is above 1 at every D and r (D 60: 1.095 at r 0.04, 1.22 at 0.055,
as with N 300); abs l1 is 5 to 15% above exact; l2 is 0.60 (r 0.04) and 0.46 (r 0.055) at D 60, below 1 and falling with m
(rates 0.67 and 0.53); at D 200 and D 40 each within 15% of D 60.

## Score of F3 and F4, 02:14 UTC

F3 (M 33 chain at D 100, 15 +- 10 min): 6.5 min, Delta 1.7450264844328 against the table's 1.745026484432. In, faster.

F4 (nk_forecast.py, D 100, J 84, M 33, M2 61, 91, 121, 141), from fc100.log and fc100.err:

| quantity | predicted | measured | |
|---|---|---|---|
| time | 40 +- 25 min | 27.0 min | in |
| peak memory | 3.5 +- 1.5 GB | 1.27 GB | out (lower) |
| block | 0.18 +- 0.05 | 0.2033 | in |
| next | 1.0 +- 0.2 | 9.53 (cuts 9.2) | out (about 9 times higher) |
| high | 0.94 +- 0.02 | 0.9543 | in |
| wide, M2 141 | 0.9 +- 0.1 | 1.77 | out |

The M 33 centre at D 100 has err 1.9e-2; I predicted the M 33 centre was fine for next. It is not: the next-column bound
is the cut term. The high-power bound is above 0.9 as predicted, so it fails.
