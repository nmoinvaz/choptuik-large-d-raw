# I1076-dh170/sheet: the one-sheet count of the last M = 3 box (caches, logs, forecasts, diagnostics)

Machine: dh170-fedora (session choptuik-dh170-i1076-me2, 22 to 23 Dec 2026).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1076

Output of `solver/inner_stokes/sheetcount.py` (branch `wip/i1076-sheet`, tip f524fa21 without its report commit) and of the
scripts in `diagR/`. Inputs are the folders `I1021-dh610/fu022mp_jump_map`, `fu022mp_jump_width` and `fu022mp_corner_r249`
of this repository. `REPORT.md` is the report, `forecast.md` holds every forecast and its score.

- `diag/`, `diag.log`: det J_3 and smallest singular value along the L root of A = 3.7873456 (item 2).
- `repeat/`, `repeat_swap/`: the six two-root points on both sheets, and the `--mutate=swap` control.
- `chain/`: the chain from the known zero to the NW corner and to the R root at (3.7873456, 0.25654321).
- `boxNW/` to `boxNW4/`: NW on R, runs 1 to 4 (run 1 keeps the two rejected points in the `.rej` file; run 4 is final).
- `boxS0/`: first SW and SE passes on L and R (R anchored on the L root at the south corner), `.acc` and `.rej` files.
- `boxS1/`: R SW and R SE with the R root at (3.7873456, 0.20654321) as anchor.
- `diagR/`: walks of the R root along A = 3.7873456 and along wf = 0.20654321, and J_3 at the gap (`jac_gap.json`).
- `accept_stats.py`, `accept_stats.txt`: accepted-hint statistics from the `.acc` files.
