# I360-dh610: the M = 7 C² point certificate, run by solver/proof/m7_c2_kit.sh

Machine: dh610 (Fedora 45, Intel i7-12700: 8 P cores with 2 threads each, 4 E cores; 62 GB). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/360

- Code: choptuik-large-d main 7d84d81c (the kit and its inputs came in at cbe9ecc6), in the worktree `~/Source/t5-i360k`.
- Python: `~/Source/venv-1274` (python-flint 0.9.0, mpmath 1.3.0, numpy 2.5.4); the kit's `setup` stage records the
  FLINT version and the commit in `logs/`.
- Command: `JOBS=6 PY=~/Source/venv-1274/bin/python bash solver/proof/m7_c2_kit.sh <this folder>`, as the user unit
  `i360-kit`. Its box is h = 1e-14 with inner widths 1e-29, 1e-31, 1e-32, and the fallback box has every width / 10
  (notes/P6_scope.md 8.7).
- Beside it on dh610: #1302's stage 2 unit (`i1302-stage2`, about 6 cores). Times here are not a benchmark.
- Expected (the Mac's pilot, raw `I360-mac/step2/kit_pilot`): about 2-2.5 h wall on 6 cores, about 0.1 GB per process.
  Every verdict and its expected value is in `summary.txt`.

## Result (2026-12-18, read by the coordinator)

The kit ran from 08:19 to 12:13 UTC (the box runs 13,268 s; steps 3539, 1184, 126) and ended with 8 unexpected
verdicts (`summary.txt`). **The M = 7 C² test fails on the main box, on the fallback box and in the search**:

- `krawczyk_main`: K(X) in int X False; relative margins +1.000, +1.000, -65.6, -63.0, -527, -508, -417, -402.
- `krawczyk_fallback`: margins down to -1803. `krawczyk_main_search`: no passing sub-box.
- The other UNEXPECTED rows (hier controls, d2check_main, d2mid_main, controls_main, recheck_main) expect the main
  test to pass and inherit its failure.

The cause, from `certify_M2.assemble` on the two stored boxes:

- |Y g(0)| / w is 18, 18, 150, 150, 120, 120 on the inner rows of the main box and exactly 10 times that on the
  fallback box: |Y g(0)| does not depend on the box (1.8e-28, 1.5e-29, 1.2e-30 for harmonics 3, 5, 7).
- Its midpoint is at most 2.9e-49 (the centre is accurate); its radius is all of it. The centre set c + Q q ends with
  max|q| 4.3e-9 (c's own radius 3.8e-87), from a start whose value tail is 6.9e-120.
- So the width of the centre trajectory's enclosure at the path's end decides the test, and a smaller box cannot fix
  it. It must shrink by about 10^3 for the main box to pass.

## The order test (`order_pilot/`, 2026-12-18)

Registered on #360 (comment 7845319429) before its runs: two pilots of the main box, 400 steps each, at Taylor orders
20/12 and 28/16 (`CERTIFY_M_NTAY`, `CERTIFY_M_NJAC`), code main 1909c4e6 (which adds the centre set's max|q| to the
pilot record). `run.sh` ran each as a user unit (`i360-ord20`, `i360-ord28`), 15:40-16:05 UTC.

| arm | ray t at step 400 | centre max\|q\| | V0 radius | W radius | s per step |
|---|---|---|---|---|---|
| 20/12 | 0.032888 | 8.73e-33 | 3.94e-20 | 5.09e-12 | 2.64 |
| 28/16 | 0.032888 | 4.34e-47 | 1.04e-26 | 5.09e-12 | 3.68 |

Reading: **REMAINDER** (bar: the 28/16 arm's centre max|q| at most 1e-2 of the 20/12 arm's at a ray t at least as
large; it is 5e-15 of it). In the order 20 kit, W's radius at the path's end is nearly the same on the main and the
fallback box (4.1e34, 3.7e34), as V0's is (7.5e11), so W's width there follows V0's, which the higher order narrows.
`ord28/` is the kit with its box runs at 28/16 (started 16:07 UTC, `run.sh`).

## ord28/: the kit with its box runs at Taylor orders 28/16 (2026-12-18 16:07–22:14 UTC)

`run.sh` ran `solver/proof/m7_c2_kit.sh` at main 1909c4e6 (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0; `setup` in
`summary.txt`): the five box runs with `CERTIFY_M_NTAY=28 CERTIFY_M_NJAC=16`, 6 jobs, about 21,950 s each with 3539,
1184 and 126 steps on the ray, the arc and the real leg; then the checks at the default orders. The finite-difference
and corner points are the order 20 kit's, copied in. `summary.txt`: every verdict as expected (0 unexpected).

| box | C² Krawczyk test | relative margins (smallest) |
|---|---|---|
| main (h 1e-14; w 1e-29, 1e-31, 1e-32) | K(X) ⊂ int X: True | +0.909 |
| fallback (every width / 10) | K(X) ⊂ int X: True | +0.991 |

- Hier control: (a7) the multiprecision zero lies in the certified enclosure, (b7) the enclosure lies within 0.60 and
  0.81 standard errors of the two hier.py zeros.
- The zero, with endpoints rounded outward (smallest passing box, θ 1.045e-4): A ∈ [2.71923774123696,
  2.71923774123697], ω/ω∞ ∈ [1.00002556319903, 1.00002556319904].
- C0–C8 (`controls_main.log`): CONTROLS ALL AS EXPECTED. D2 passes on the main box and its four controls fail; the
  recheck in mpmath passes and its mutation fails; the corner check passes and its control fails.
- The C² test on the D2 control boxes (w0, chart, lin2) is reported only (INFO): each exits 1.
