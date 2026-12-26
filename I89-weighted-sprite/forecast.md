# Forecast (written 2026-12-26 12:07 UTC (from date -u), before any number of this task)

Step 1. Operator norm of the far operator K on powers >= J+2 (J 90, r 0.04), norm = l2 with weight (1+(p+|mu|)/J0)^s
(J0 = 1 is t5's weight, J0 = 90 the same shape scaled to the block). Basis of the guess: the symbol
(e + 1/(2J+3)) sup|c|^2 / r with sup|c|^2/r = 29.0 / 29.2 / 28.0 / 27.7 at D 100 / 60 / 50 / 40 (low_symbol.csv, A_FINITE_D_LOW.md
section 1), times (1 + 10 %) for the commutator of the weight, and the one-column l2 values 0.418 / 0.604 / 0.843 as lower bounds.

| D | forecast of the norm (range) |
|---|---|
| 100 | 0.48 (0.42 to 0.58) |
| 80 | 0.57 (0.50 to 0.68) |
| 60 | 0.72 (0.62 to 0.85) |
| 50 | 0.82 (0.70 to 0.98) |
| 40 | 0.97 (0.82 to 1.15) |

The bound (b), (c) should lie 5 to 25 % above the measured norm. The measured norm approaches sup|c|^2 from below only as the
section grows (Toeplitz), so a section of 60 powers by 30 harmonics may sit 3 to 10 % low.
K_s (sharp constant of the Cauchy-Schwarz product bound, J0 = 1): s 1.5 about 2.1, s 2 about 1.6 (limit sqrt(2) |w^-1|_2 with
|w^-1|_2 = 1.45 and 1.15); the proved constant 2^(s+1/2) |w^-1|_2 is 5.8 and 6.5. With J0 = 90 all of them scale by about J0.
Whole bound at D 100 (step 4): high powers 0.55 to 0.65 (was 0.954); block 0.2 and next 9.5 unchanged unless the centre has more
harmonics (the cut term is the centre's err 1.9e-2 times |X'A|); wide 1.77 at Lm 141 unchanged to within 30 %. Verdict forecast:
the weighted norm closes the high powers down to D 50 at J 90, and does not by itself close D 100 (the harmonic cuts do not
depend on the far norm); a gain in the cut terms is possible only from the harmonic weight (a strip, sigma), which is not t5's idea.

## Score (written 2026-12-26 after the runs; every number is in solver/inner_conv/data/far_weighted.csv)

| D | forecast (range) | measured norm, 60 powers x 7 odd harmonics, s 2, J0 90 | in range |
|---|---|---|---|
| 100 | 0.48 (0.42 to 0.58) | 0.551 | yes, upper half |
| 60 | 0.72 (0.62 to 0.85) | 0.804 | yes, upper half |
| 40 | 0.97 (0.82 to 1.15) | 1.132 | yes, at the top |
| 80, 50 | 0.57, 0.82 | not run | |

All three point values were low by 12 to 17 %. The cause: the forecast used sup|c|^2/r = 29 to 28, which is the best over r (r 0.055 to 0.06);
at the certificate's r 0.04 it is 36.4 (low_symbol_a.csv), and I read the notes' table too quickly. The ranges contained the results by luck of their width.
Bound over measured: forecast 5 to 25 %, found 10 to 12 % at r 0.04 and 29 to 32 % at r 0.055. K_s (J0 1): forecast 2.1 (s 1.5) and 1.6 (s 2) for
the sharp constant, found 2.14 and 1.75; proved 5.8 and 6.5 as forecast. Whole bound at D 100: high powers forecast 0.55 to 0.65, found 0.611 (bound); block, next
and wide not recomputed. Verdict forecast ("closes the high powers to D 50 at J 90") was wrong: D 59 (bound below 0.9); the guess that the harmonic weight
brings a gain came out as the strip result (sigma 0.32 against 0.13), larger than guessed.
