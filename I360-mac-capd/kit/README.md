# Kit: CAPD runs of Theorem A(7)'s covering and box path (#360)

Input for `solver/proof/capd_flow/pilot.sh` and `run_full.py` (branch `wip/i360-capd7`).

- `pilot_mac.log`: row 21 from its stored set at |u| = 45.54 to its first disc (arc21_1), on the Mac, with the settings of
  the covering (128 bits, order 24, tol 1e-20, V/8 and 128 c). `pilot.sh` repeats it.
- `box/`: `box_start.py`'s files for the box path: `point.txt` (y(p^) alone), `c1.txt` (X' and its derivative columns),
  `path.txt`, `chart.json` (p^, tilt, X'), `at.json` (the enclosures at |xi| = 0.056). Start values: `fixed_point_M_b.py`.
