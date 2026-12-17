# I1274-mm5/m456_noise: read-only noise analysis of the h22 walk states W41-W66r (answer to t5's m456)

Machine: mm5 (Mac mini M5 Pro). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274

No solver run. Each script reads the stored npz, json or csv of `I1153-mm5/frontier/h22/` (run from that folder, venv-1274,
`python -I`) and prints a table; its output is the `.out` of the same name. Written 2026-12-17 12:3x UTC.

| script | what it measures |
|---|---|
| `dround.py` | dDelta/dD from the exact decimals of main's `delta_tilted_lowD.csv` (origin/main 23a065f8, copied here), the rounding of D to a double, and the 6th difference (d6) that rounding would give |
| `meta_cmp.py`, `design_cmp.py` | which meta entries of the 26 kept states (points 42-67) differ |
| `table.py` | d6 of Delta, of c0, of node 6 p and of node 21 m against the chart margin of the state |
| `d6node.py`, `d6hi.py`, `d6k.py` | d6 in D of every block: by node and field in grid space, by harmonic band, per harmonic |
| `phase.py`, `tails.py` | phase and size of single harmonics against D; the tail amplitudes |
| `startvsfinal.py` | final state minus built start, and the d6 of the starts, W59-W66 |
| `replan_dz.py` | how far the R5 replans moved the state |

Control: d6 of the exact Delta reproduces the walk checks' values (2.456e-11, 1.645e-11, 1.08e-11 at points 64, 63, 62 of the
centre); the coefficient norm of the 6th difference prints as 30.397 = sqrt(924).
