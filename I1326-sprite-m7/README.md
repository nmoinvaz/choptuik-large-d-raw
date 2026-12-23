# I1326-sprite-m7: the second zero of the selection at seven harmonics and its slope Delta_1

Machine: choptuik-sprite2, 2026-12-22 and 23.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: `solver/proof/m7_zero_mp.py`, `solver/inner_pert/first_order_mp.py`. Notes: `notes/FIRST_ORDER.md` 9, `notes/HARMONY.md`.

- `zero7_r010.*`, `zero7_r009.*`: Newton at matching radii 0.10 and 0.09. The zero is the last `p_out` line of each log; the JSON's `zero` is one step older.
- `zero7_r010n.*`: another order of modes, which wandered off and was stopped. `zero7.*`, `run7.sh`: radius 0.12, which stalled.
- `slope7_r0.10.*`, `slope7_r0.09.*`: Delta_1 at the zero of `p7.txt`. `forecast_b.txt`, `forecast_s.txt`: forecasts before the runs.
- `g_*`, `gtest.*`: tests of the jump at the start point.
