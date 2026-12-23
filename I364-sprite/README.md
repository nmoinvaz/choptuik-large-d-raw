# I364-sprite: the fixed-sector form of B5(1) at M = 3 and 5, double-precision inner numerics (numerical evidence)

Machine: Fly sprite (x86-64 Linux), Python 3.14 environment `~/venv` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0), run
under `nice -n 10`, 2026-12-22 03:07 to 04:30 UTC. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364
Branch: `wip/i364-fixed-sector` of the main repository; the scripts are `solver/proof/n0_inner.py`, `n0_levers.py` and
`n0_branch.py`, and the write-up is `proof/B3_scope.md` section 10.

Nothing here is a bound or a certificate.

| File | What it holds |
|---|---|
| `inner_M{3,5}_u<u*>.json`, `.log` | `n0_inner.py --M=3` or `--M=5 --ustar=<u*>`: x_Phi per harmonic, the sup on the path, the label distortion r(u*), the matrix R~, and the transport generator's mu_+, V, V^-1 |
| `inner_M1_withV.json`, `.log` | the same at M = 1 with `--withV` (z0 = 2e-3; the stored #366 rows have z0 = 1e-3) |
| `inner_M3_z2_u0.0081.json`, `inner_M3_z2_u0.0125.json` | `--z2`: the forced part of the O(1/n^2) correction (about 14 min each) |
| `inner_M3_z0_1e-3.json` | M = 3 with `--z0=1e-3`, the start sensitivity |
| `n0_inner_check_M{1,3,5}.log`, `..._mut_sign.log` | `n0_inner.py check` and its control `--mutate=sign` (exit 1 when the control is caught) |
| `n0_inner_rscan.log` | `n0_inner.py rscan`: r(u*)/u* below 0.006 at M = 1, 3, 5 |
| `levers_M{1,3,5}*.log`, `levers_M{3,5}_{r,inv,strict}.json` | `n0_levers.py levers` with `--terms`; the readings r, inv and strict of the factor 1 - ||R||; `levers_M3_mut_lever_ustar.log` is its control |
| `n0_branch_M{1,3,5}.log`, `n0_branch_M1_mut_thetaA.log` | the branch point z* of Y_in (M = 1 is the planted check), and its control |
| `n0_branch_stokes_M{3,5}.log`, `..._mut_cossign.log` | the Stokes-geometry growth test and its control |
| `n0_branch_arc_M3_rho*.log` | Y_in along the arcs |rho| = 0.04 and 0.07 at M = 3 |
| `m1_identity/` | `n0_inner.py` before and after the `--M` edit at M = 1: JSON, logs, `cmp_m1.sh` and its output |
| `forecast.md`, `run_m3.sh`, `run_m5.sh`, `tables.py`, `terms.py` | the forecast written before the runs, the batch scripts, and the scripts that made the note's tables |

`margin/` holds B7's margin at M = 3 and 5 (proof/B3_scope.md section 11): the outputs of `n0_margin.py` and of `n0_levers.py --margin`. Its own README lists the files.

`b8gain/` (2026-12-22, proof/B3_scope.md 14): `forecast.md`, `REPORT.md`, the logs of `b8_gain.py` (`check`, its eight controls, the bound-mode scans at M = 1, 3, 5, the sampled scans, ablations and weights).

`b8cert/` (2026-12-22, proof/B3_scope.md 15): `forecast.md`, `REPORT.md`, the logs and records of `b8m3_ref.py`, `b8m3_cert.py` and `b8m3_h8.py`: the M = 3 certificate of B8 and (H8)(ii) in arc mode, its scans over the box and its controls. Reviewed in `b8review/`.

`b8review/` (2026-12-22, proof/B8_M3_review.md): the independent review of `b8cert/`: `forecast.md`, `REPORT.md`, the logs of the `b8m3_review_*.py` scripts and their controls. `b8review_rerun/`: eleven of those runs and checks again after their precision settings moved out of import time (`summary.txt` has the exit codes). `b8cert_L0fix/`: the (H8)(ii) records of `b8m3_h8.py` with ln n0 read as its decimal, in seven parallel pieces; the largest relative change is 4.4e-10.

## lc3/: Lemma LC(3) (proof/B3_scope.md 16), 2026-12-23

Logs and records of `solver/proof/b8m3_lc.py` on a Fly sprite (python-flint 0.9.0, FLINT 3.6.0, 256 bits): closures, contraction, exponents,
the direct check, the controls (`*mut*`), and `forecast.md`.

- `lc3_review/`: the independent review of Lemma LC(3) (`proof/LC3_review.md`, `solver/proof/lc3_review.py`), 2026-12-23, choptuik-sprite1. `rerun/` is the coordinator's rerun of its checks and controls (`jobs.txt`, `summary.txt`).
