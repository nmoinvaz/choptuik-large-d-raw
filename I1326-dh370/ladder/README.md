# I1326-dh370/ladder: the fifth echoing solution at D = infinity (M = 5 and M = 7 runs of third_zero.py)

Machine: dh370 (dh370-fedora). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch wip/i1326-ladder of the code repository (solver/inner_stokes/third_zero.py, solver/proof/m7_wind.py).
- known/: M = 5 tunes at the fourth zero (160 and 256 bits), the locate from a displaced start (loc/) and its control
  with one iteration (ctl/, must not locate).
- path/: continuation from the fourth zero toward the forecast (160 bits).
- grid1/: the first winding grid (160 bits), abandoned after three points for cost.
- grid2/: the winding grid of the fifth zero's box at M = 5 (128 bits, order 18, local tolerance 1e-24; grid2.jsonl are the
  records, pts/ the tunes, points*.out the drivers' logs, pts.csv, cells.csv and need.txt the first count).
- loc5/: `third_zero.py locate` at M = 5, 160 bits, on the fifth zero (locate.jsonl; e*.json are the tunes).
- cheap/: the test of the 128-bit numerics against 160 bits at one point.
- m7/: M = 7 tunes at the fifth zero (t0 at 256 bits, c0 at 128 bits; t0_untuned_start is a killed first start).
- forecast.md: the forecasts and their scores, written before the runs.
