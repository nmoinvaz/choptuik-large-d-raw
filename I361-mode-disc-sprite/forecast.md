# Forecast (written 2026-12-26 01:30 UTC, before `mode_disc_check.py all`)
- Time: 10 to 15 minutes (two tests of about 3 and 5 minutes, four mutations of 1 to 3 minutes each).
- Result: every unmutated command exits 0; bpower, halfi, noW, smallJ, noe and exponent exit 1.
- Constants: solution 1 J 111 to 123, M 59 to 65; solution 2 J 254, M 122.

# Score (2026-12-26 01:55 UTC)
- Time: forecast 10 to 15 minutes, took about 9 (the first `all` run, 01:30 to 01:39). Faster than forecast.
- Result: every unmutated command exited 0 and bpower, halfi, noW, smallJ, noe, exponent exited 1, as forecast. The J, M ranges matched, but I had
  already seen them from `constants` before writing the forecast, so they are not a test of it. Added after the forecast: `symbol` (exit 0) and
  `symbol --mutate=sign` (exit 1). `all` exits 0 (ALLEXIT 0 in ~/outmodedisc/all4.log); the three CSVs of the last run equal those committed.
