# I1326-s4-low-macm3: solution 4 from D 30 down by the center series

macm3, https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: solver/inner_conv/series_low.py and ladder_newton_n.cpp on branch wip/i1326-s4-low of choptuik-large-d (build
-DFL=4 -DIL=2, with the stop rule of e6704cab8; the first solves at D 22 used the older rule). states/: one gzipped
state a solve, s4_D<D>_M<M>_J<J>.txt.gz ("M J a", omega, then for each power re and im of the odd harmonics of Y and
Z). seed/: the start states, solved by the coordinator at a = 0.07. walk.jsonl: one record a point. solver.log: the
solver's output. logs/: the walks. probe_a0.08/: D 22 at a = 0.08, where J 200 is off by 1.7e-3 in Delta. stoptest/:
one more step on a finished state with the new stop rule.

From D 11 down (2026-12-26) new solves use the double-double build of commit ae7351cab (-DDDNUM, ladder_dd.h) and that commit's
series_low.py. dd/: check.py (one solve from a neighbor's state) and its logs: D 12 reproduces the stored Delta. old-mp/: walk.jsonl
and the D 10 and D 11 states of the earlier build. walk.jsonl holds the redone D 11 point.

rt/: RT starts made from the series states by solver/rt/series_to_rt.py of wip/i1326-lowd-speed (14c513d18). rt/start-top/ uses a copy with the lapse integrated to v = 0.98 (src.diff; 0.97 stops short of the light cone below D 10).

- `rt/floor/`: the converter's harmonic floor against the lapse top and the grid in time (`floor_table.csv`, `floor_table.sh TOP GRID`
  runs, `floor_rows.py` per output row). The converter used there is `src` with `series_to_grid.py`'s `top=0.97` replaced by the
  environment variable `LAPSE_TOP`. `D*_b106.log`: the last map in 106 bits.
- `rt/start-dd/`: starts whose last map ran in 106 bits.
- `dd/record.py` appends a `walk.jsonl` record from states solved by `dd/check.py`; `dd/atest.py` solves at another a.
- `dd/*.txt.gz`: states in dd/ that are not copies of one in states/ (solves at another a, and the D 14 to 16 solves).
- `rt/scripts/`: the diagnostic and driver scripts of the converter runs; `rt/d12/`: D 12 maps.
- `rt/start-dd/`: since 2026-12-26 13:00 UTC the maps run in double-double on 8 points of t per grid angle (branch wip/i1326-s4-conv); older start files are faulty from D 11 down.
