# I1326-macm3: the low-frequency zero x2 of the D = infinity problem at seven harmonics

Machine: macbook-air-m3 (Apple M3). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

2026-12-22, `solver/proof/m7_zero_mp.py` and `m7_wind.py` on main's code of that day. notes/HARMONY.md has the result.

- `REPORT.md`, `part.md`, `forecast.md`: the run's report, the note's text, the forecasts written before each run.
- `m5x2/`: x2's M = 5 zero checked in multiprecision.
- `m7x2/`: the tune and Newton at M = 7 (`n12.json` is the zero, radius 0.12; `n10.json` radius 0.10; `zero4` started from F7 = 0 and diverges; `geo320` 320 bits).
- `ctl/`: the known zero's winding cell with the same tune (control). `grid/`: the winding count around x2's M = 7 zero.
- `s2/`: the stored M = 5 state, its controls and the table's M = 7 row. `bin/`: the shell and Python helpers.
- Every start series here was cut at 129 terms instead of at its smallest term (`certify_M_sys.optimal_n` underflowed below a start radius of about 0.06).
