# Forecast (written 2026-12-23 before the long runs)
- ex99_700 table (orders <= 99 at L0 = 700, Crude levels): about 15 to 25 min (nu = 61 at 264 s, cost ~ nu^2). Result: levels share <= 1e-13 of X(0).
- bounds at nu = 351 over l < 635 (new B2, D'): B2/D' ~ 1e-24 (C is tiny at q = 0.035); B0 ~ 0 beyond nu = 301; B1/D' is the open number. Guess: B1/D' < 1 for
  l < 635 at nu = 351 only if the e^(l r^2/(mu nu^2)) growth of the order-r exact factors is paid by eps^r x_r; I expect it fails near l = 400 to 635 at nu = 351 and closes from nu about 600 to 1000.

## level_run N0 = 351, Lmax = 1010, N1 = 551 (mu 0.9, q 0.035, cl 1.81) -- written 06:50
- Time: exact orders to 351 about 10 to 12 min (700-long table took about 6 min), then per order 4 to 8 s: 100 orders, about 10 to 15 min. Total about 25 min.
- Result: at nu = 353 the level clears Lemma U by about 10 dex (levelscan: 3.9 at 251, 59.6 at 501); X_nu(l)/T_nu(l) <= 0.5 at every nu (the true majorant rate is 0.0092 against q = 0.035, a margin of 3.8 per step); no failure expected.

## Scoring (written at the end)
- exf99_700 table forecast 15 to 25 min: slow MajC took 700 s (about 12 min): better than forecast; the arb_poly version does the same table in 6 min (351 orders) and the 2910 table in 590 s.
- level_run N0 = 351 forecast: not run to the end; abandoned at its first gate because B0 (rho trick) is 1e70 at nu = 353 (not forecast): the plan changed to N0 = 99.
- bounds at nu = 351, l < 635 (N0 = 99): forecast "fails near l = 400 to 635, closes from nu about 600 to 1000": wrong in the helpful direction. With D' (true |a|) the ratio is 0.95 at 351 and 0.56 at 553; B2/D' about 1e-22 (forecast 1e-24).
- direct run to 551 forecast 25 min: 30 min (1768 s), result closes with worst 0.4748 (forecast: no failure expected): right.
