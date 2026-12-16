# I1274-dh170/d3100_m320_h22: gamma at D 3.01, M 320, by residual inverse iteration (rii.py) on mm5's 22-node walk state W29 (#1153 h22)

Machine: dh170 (i7-7700, 4 cores / 8 threads, 32 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), hc 15:13 UTC 15 Dec 2026 (its header read 15:25; t5 corrected it): gamma at D 3.01, the walk's 3.010 mark, on mm5's 22-node state W29, 27 steps below the table's lowest
reading (3.01084375), while macm3, dh370 and dh610 read D 3.01075 to 3.0108125. The recipe is `../d3109375_m320_h22/`'s (chain.sh with F, Z, SG, TH and the --save name changed; `rule.py` unchanged, cmp;
`watch_newton.sh` with its paths changed), the same checks and stop rules (a failed check, or the control passing, stops before the main run; a Newton step above 1e-26 stops before the factor), **8 threads**
(the machine is idle; the last factor took 46,288 s at 4 threads), sigma 8.9176 (t5: a quadratic in (ln(D-3), ln lam) over the lowest 6 M 320 readings gives 8.91777; degree 2 and 3 over
the lowest 5 to 10 readings give 8.9175 to 8.9178, one outlier 8.9189). Written 2026-12-15 15:13 UTC, before any check line; `forecast.md` at the same time.

## Input

`I1153-mm5/frontier/h22/W29/nh31h22w_D3.0100_M320.npz` at raw a8f338569 (extracted by `git show a8f338569:` after a fetch; kept out of this folder as `~/Source/i1274-scratch/in_W29_3100h22.npz`).

- sha256 f397a82edd93b53d2b81c6ade0bc4976dca4c084d61b358c081255fa0bc914f0 (1016274 bytes)
- D 3.01, M 320, tilted chart (A 0.00145, kappa 5.5), 22 nodes, 2431 tilted steps (the plan the state was solved on; its own plan has 2057), converged at 5 Newton calls, |F| 5.485e-27.
- Delta 2.0645998659857332494488082943608390899884169593752.

## Tool and settings

`hp/i1274/rii.py` from the worktree `choptuik-m937` (main 937cee01c), venv `venv-m937`, `nice -n 10`, `timeout 60h`, 8 threads.
Checks, each `--tilt --check_only --sigma 0`: `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`), then `rule.py`. Main run: `--tilt --storage block --plan stored --sigma 8.9176
--threads 8 --tol 1e-15 --max_it 16 --newton 2 --compare --save d3100_m320_h22_newton.npz`.

## Checks (15:16 UTC 15 Dec)

plain 8.596e-25, stored 8.595e-25, control (`--mutate=chart`) 2.832e-04; `rule.py`: go (15:15:53 UTC). Units: `i1274w29` (chain.sh, started 15:14 UTC), `i1274w29w` (watch_newton.sh).

Note on the checks (t5, hc 15:17 UTC 15 Dec): the plain and stored |F| of 8.6e-25, against the walk's 5.5e-27, is a matching difference. rii.py matches at the valley node (match 6), mm5's walk solver at the state's match node; the same state on rii with --match out gives the walk's value (macm3 found it at W5, raw I1274-macm3/d3107500_m320_h22/README.md, a30b06386). rii's --newton 2 steps converge the state in its own arrangement, and the watcher still stops the unit on a step above 1e-26.

## Result (13:50 UTC 16 Dec; the unit ended 13:50:07, rc 0)

lam 8.9177931589197778307, gamma 0.11213536602379899876 (D 3.01, M 320, 22 nodes, sigma 8.9176, 8 threads, 4 iterations, correction 6.674e-19, residual 9.098e-24, wall 81,254 s, cpu 763%, peak 3.236 GB). Newton |F| 4.404e-28 and 1.829e-27; compare step lam +3.066e-20.
Saved state after the second Newton step: `d3100_m320_h22_newton.npz` (sha256 7233023e7fadc36f998601d5186e90935b64cac27bf62ada80111e861606bd4d). Forecast scored in `forecast.md`.
