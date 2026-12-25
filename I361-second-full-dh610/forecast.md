2026-12-25 09:55 UTC, t5, before the run. compare at (100, 81, 80), 24 random columns with the edges, mu = 0, omega and the worst.
Exit 0: the program's norm of R plus its bound is at or above the ball-arithmetic one in every column (slack 1e4 to 1e6), largest |R - R_exact| 1e-11 to 1e-10,
classes 0.395322 both to 6 digits. Time 1.7 h for the block, 1 to 3 h for the columns; memory 20 to 35 GB. Then verify with the kept inverse: check_dd on 7 columns
passes with a largest difference over bound below 1e-4, all other numbers as in full.log.
