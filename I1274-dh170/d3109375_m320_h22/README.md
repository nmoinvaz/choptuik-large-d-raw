# I1274-dh170/d3109375_m320_h22: gamma at D 3.0109375, M 320, by residual inverse iteration (rii.py) on mm5's 22-node state R1fin (#1153 h22)

Machine: dh170 (i7-7700, 4 cores / 8 threads, 32 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), hc 14 Dec 2026 (after R2 was taken into the table): the recipe of `I1274-mm5/d31090625_m320_h22/` on R1fin's
22-node state, on the threads c leaves free; it replaces the table's 21-node reading at D 3.0109375 (macm3's, raw 118586084). Written 2026-12-14 14:57 UTC, before any check line;
`forecast.md` at the same time.

## Input

`I1153-mm5/frontier/h22/R1fin/fin3109375h22_D3.010937_M320.npz` (raw 2e778735d; extracted by `git show origin/main:` after a fetch, kept out of this
folder as `~/Source/i1274-scratch/in_R1fin_3109375h22.npz`).

- sha256 602c96af431e92af5ee38655fa550f38d7c44cbeaee8cc1860541a95aa42b3ea (1003722 bytes)
- D 3.0109375, M 320, tilted chart, 22 nodes, 2366 tilted steps, converged (|F| 2.50e-27 at 2 steps); Delta22 2.0793332003708000432091892297413254014433648566662.

## Tool and settings

`hp/i1274/rii.py` from the worktree `choptuik-m937` (main 937cee01c, no change to `hp/i1274`), venv `venv-m937` (multishoot 10.1.0, multisolver 0.9.0,
multidouble 10.0.0), `nice -n 10`, `timeout 60h`, **4 threads** (c of h22fin keeps its 4). `chain.sh` is mm5's with the paths, build and thread count changed;
`rule.py` is mm5's unchanged (cmp).

Checks, each `--tilt --check_only --sigma 0 --threads 4`: `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`), then `rule.py`: go when
stored is at most 1e-14 and control above 1e-10. Main run: `--tilt --storage block --plan stored --sigma 8.7694 --threads 4 --tol 1e-15 --max_it 16 --newton 2
--compare --save d3109375_m320_h22_newton.npz`. `watch_newton.sh` stops the unit before the factor when a Newton step ends above 1e-26.
Stop rule (t5): a failed check, or the control passing, stops before the main run; a Newton step ending above 1e-26 stops before the factor.

Units: `i1274r1h22` (chain.sh, started 14:57 UTC 14 Dec), `i1274r1w` (watch_newton.sh, tested on a planted line: stays quiet on a Newton line at 3.7e-29, stops a test unit on 2.1e-25).

## Result (2026-12-15 15:06 UTC 15 Dec; the unit ended 15:06, rc 0)

lam 8.7697970654883007274, gamma 0.11402772407759473957 (D 3.0109375, M 320, 22 nodes, sigma 8.7694, 4 iterations, correction 1.024e-17, residual
3.286e-22, wall 86,397 s, peak 3.049 GB). Against macm3's 21-node row (`I1274-macm3/d3109375_m320/`, lam 8.7697928970142805871, gamma 0.11402777827746136984):
gamma22 - gamma21 = -5.4200e-8, lam22 - lam21 = +4.1685e-6. Saved state after the second Newton step: `d3109375_m320_h22_newton.npz` (sha256
d269ee3e93c6dca731a3fa72b70f5859d9260a40efc911ffb38a4bd77f908d75). Forecast scored in `forecast.md`.
