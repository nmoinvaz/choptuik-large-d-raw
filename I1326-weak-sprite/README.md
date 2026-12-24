# I1326-weak-sprite: winding counts of the selection rule at M = 3 for small A, high and low frequency (no zero found)

Machine: Fly sprites choptuik-sprite3 and (a6/) choptuik-sprite4 (x86-64 Linux, 8 cores), python-flint 0.9.0, 2026-12-23 and 24. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Tools: `solver/inner_stokes/third_zero.py` and `gap_count.py` of branch wip/i1326-gapcount (96c61191); radius 0.12, 128 bits, Taylor order 20, tolerance 1e-22.

- `hf25/final/`: the finished counts. Area 3: A 0.25 to 1.75, w 1.05 to 2.55, 231 cells. Area 4: A 1.65 to 3.95, w 1.80 to 2.50, 161 cells. Every cell has winding 0 and every point a value. Grids `gap3/`, `gap4/g_grid.jsonl`, cells `cells.csv`; `mut.txt` is the control with one sheet changed (exit 1).
- `hf25/redo4/`: two points of area 4 computed again from nearer starts (their harmonics had moved 1.1e-3, bar 1e-3).
- `hf25/plant.log`, `hf25/plant4b.log`: a zero planted in each area is counted once, and not without the plant. `hf25/plant4_edge/`: the first plant of area 4 stood on a grid line (A 2.85) and was counted in two cells.
- `hf/`: the first run, to w 3.45. Above w 2.55 the solver's arc runs into a singularity and most points have no value.
- `weak3/`: the box A 0.3 to 2.9, w 0.3 to 1.1, with its planted runs. Six cells have no value: two at solution 1 (A 2.7265, w 1.0156) and four at A 2.51 to 2.91, w 0.31 to 0.61, which `a9/` counts again.
- `areas34/`: areas 3 and 4 as `hf25/final/` counted them, each grid beside the records it names (from `hf/`, `hf25/` and `redo4/`).
- `a6/gap6/`: area 6, A 3.95 to 5.55, w 0.30 to 1.10 (sprite 4). 31.74% winding 0, the rest not resolved.
- `a9/gap11/`: area 11, A 2.45 to 3.95, w 0.30 to 1.10, run as "area 9" (`gc.py`). 45.83% winding 0, the rest not resolved. `gap11_pass2/`: the pass before the last.
- `*/pts.tar.xz`: the record of every tuned point. Unpack each in its own folder before `gap_count.py cells --dir=`.
