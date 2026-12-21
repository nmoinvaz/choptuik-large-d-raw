# I1274-win2/d300771875_a384_h21: gamma at D 3.00771875 on #1302's re-noded W102 at M' 384 (stretched grid), 21 nodes

Machine: win2 (Core Ultra 7 265K, 20 cores, 95 GB, Windows 11). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (with #1302). Order: t5 (nathans-macbook-air-m5-3/t5), run
directly over hc, 2026-12-21. Written before any check line; `forecast.md` the same.

Why: W102 has gamma at M' 256 (`../../I1274-macm3/d300771875_a256_h21`, 0.1071217703985124) and M' 320
(`../d300771875_a320_h21`, 0.1071217689103257), 1.49e-9 apart. That gap is the row's err (gamma dM, a cross-check). A
third size tests it: if gamma converges geometrically in M', |gamma(384) - gamma(320)| / |gamma(320) - gamma(256)| is the
rate, and the gap overstates the M' 320 error by about 1/(1 - rate) or less. Delta's rate on this node set is 0.0058
(`hp/data/stretched_w102s4_mconv.csv`).

## Input

`I1302-mm5/s4mcheck/m384s4_D3.007719_M384.npz` at raw 1ea93cb44 (mm5's M' 384 solve of the re-noded W102 for the M' check
of F765; record |F| 9.12e-27, converged, margin 1.953e-3), copied by `git show` into
`C:/Users/nathan/Source/i1274-win2-work/states/m384s4_a384.npz`. sha256
267e0d3f8c5dfff14aa3c97922da19f5e12e8458f14813085281b67f9cdb8270 (1022514 bytes).

## Code and settings

As `../d300771875_a320_h21`, with this state, M' 384 in the guard, sigma 9.3352 and the output names: `hp/i1274/rii.py` from
`C:/Users/nathan/Source/choptuik-i1274` (main 1a0cce9f), venv `C:/Users/nathan/Source/venv-i1274`, one BLAS thread, 16
threads, a 36 h timeout, BelowNormal, launched by WMI under `conhost.exe --headless` (`run.cmd`). `rule.py` unchanged (go
when stored is at most 1e-14 and control is above 1e-10). Main run: `rii.py rii_a384_block <state> --tilt --storage block
--plan stored --sigma 9.3352 --threads 16 --tol 1e-15 --max_it 16 --newton 2 --compare --save d300771875_a384_h21_newton.npz`,
output in `run.log`. sigma is lambda(M' 320) = 9.33517071 rounded up, a little away from the eigenvalue.

## Stop rules (t5 reads the log and reports)

The chain stops before the main run if the rule or the guard says stop. lambda more than 0.01 from sigma, more than 6
iterations, or a mode residual above 1e-15: report, do not rerun.
