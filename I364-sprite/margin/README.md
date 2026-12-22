# I364-sprite/margin: B7's margin at M = 1, 3 and 5, Lemma P in double precision (numerical evidence)

Machine: Fly sprite (x86-64 Linux), Python 3.14 environment `~/venv` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, numpy, scipy),
run under `nice -n 10`, 2026-12-22 04:52 to 06:21 UTC. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364
Branch: `wip/i364-margin` of the main repository (from `merge/i364f`); scripts `solver/proof/n0_margin.py` and `n0_levers.py`
(`--margin`); write-up `proof/B3_scope.md` section 11. The inner files of section 10 are in `../` (`I364-sprite/`).

Nothing here is a bound or a certificate.

| File | What it holds |
|---|---|
| `forecast.md` | the bars (M = 1) and the forecast (M = 3, 5), written 05:05 UTC after the M = 1 planted run and two exploratory M = 3 runs |
| `margin_M1.json`, `.log` | `n0_margin.py --M=1 --ustar=0.0081,0.0125,0.04`: J, chi max, l~ rows, r, the cube box with three offsets g(p^) (computed, certified, 0) |
| `margin_M3.json`, `.log` | the same at M = 3, `--ustar=0.0081,0.0125,0.0275,0.04 --boxes`: three boxes and their corner tests |
| `margin_M5.json`, `.log` | the same at M = 5, `--ustar=0.0081,0.0165 --boxes` (15 minutes); the corner tests there are at the noise floor |
| `scan_M3.json`, `.log` | `n0_margin.py scan --M=3`: tilted and singular-direction boxes of outer half-width 10^-10 to 10^-7, min over dX, corner error, Krawczyk matrix, margin |
| `trust_M3.log`, `trust_M5.log` (`.json`) | `n0_margin.py trust`: the Krawczyk matrix of the singular-direction box as the box is scaled down; a floor at M = 5 |
| `check_M{1,3}.log` | `n0_margin.py check` (exit 0) |
| `check_M{1,3}_mut_{transpose,jac,dw,jstart,conv,dual}.log`, `exit_codes.txt` | the mutations; each exits 1 (caught); `exit_codes.txt` has the exit code of every run |
| `levers_M3_{r,inv}_{theoremA,svd_1e-09,cube_1e-09}_x1_{raw,cal}.log`, `levers_M3_{r,inv}_svd_1e-09_x10_{raw,cal}.log` | `n0_levers.py levers --M=3 --margin=margin_M3.json --mbox=<box> [--mscale=10] [--margin_cal --margin1=margin_M1.json]`, both readings of 1 - ||R||; `x10` is the box of weakest outer width 10^-8 |
| `levers_M5_{r,inv}_svd_1e-09_x1_{raw,cal}.log`, `levers_exit.txt` | the same at M = 5 with `margin_M5.json` |
| `default_identity/` | `n0_levers.py` before (the base commit's file) and after the `--margin` edit on three commands, output and `cmp`: identical (`summary.txt`) |
