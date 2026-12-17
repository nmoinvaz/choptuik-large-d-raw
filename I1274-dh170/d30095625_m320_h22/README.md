# I1274-dh170/d30095625_m320_h22: gamma at D 3.0095625 on the walk state W43, M 320, 22 nodes

Machine: dh170 (i7-7700, 4 cores / 8 threads, 32 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), hc m406, 16 Dec 2026: gamma at D 3.0095625 on W43's state, M 320, 22 nodes. The recipe is `../d3100_m320_h22/`'s unchanged (checks, `rule.py` cmp, `watch_newton.sh` and its stop rules,
`--newton 2 --compare`, block storage, stored plan, venv-m937, `nice -n 10`) except the state, D, paths, sigma and **4 threads** (8 threads cost 1.15 times in the factor and 1.25 to 1.29 in the Newton steps against 4).
sigma 8.99100 (t5: a quadratic in (ln(D-3), ln lam) over the lowest 6 M 320 readings, la.polyfit, lowest D 3.00990625; degree 2 and 3 over the lowest 5 to 10 give 8.990998 to 8.991002; the same fit from the 6 rows above
predicts the lowest row to 1.7e-6, 8.9332439 against 8.9332456 read). Written 2026-12-16 13:51 UTC, before any check line; `forecast.md` at the same time.
Build: venv-m937 as ordered (main 937cee01c); venv-m55e (main 55e8acb2) was cleared for the next job by m384 but m406 names the d3100 recipe unchanged, so the build is the same one as the neighbors' rows.

## Input

`I1153-mm5/frontier/h22/W43/nh3095625h22w_D3.009562_M320.npz` at raw 0dd9924cf (extracted by `git show 0dd9924cf:` after a fetch; kept out of this folder as `~/Source/i1274-scratch/in_W43_30095625h22.npz`).

- sha256 46e25a6ab8e4283159b5134d6fcfd83355aa4a3f868501033963c86616e2852f (1016294 bytes; t5: starts 46e25a6ab8e42831, 1016294 bytes: checked equal)
- D 3.0095625, M 320, tilted chart (A 0.00145, kappa 5.5), 22 nodes (last 0.95, 0.975, 0.9875), 5712 tilted steps in the stored plan (its own plan 2545 used 2431), converged at 4 steps, |F| 2.84e-27.
- Delta 2.0575736932185844825004381810968675043575182172665.

## Tool and settings

`hp/i1274/rii.py` from the worktree `choptuik-m937` (main 937cee01c), venv `venv-m937`, `nice -n 10`, `timeout 60h`, 4 threads.
Checks, each `--tilt --check_only --sigma 0`: `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`), then `rule.py`. Main run: `--tilt --storage block --plan stored --sigma 8.99100
--threads 4 --tol 1e-15 --max_it 16 --newton 2 --compare --save d30095625_m320_h22_newton.npz`.
Report: at the Newton gate and at the end.

## Result (09:40 UTC 17 Dec; the unit ended 09:40:29, rc 0)

lam 8.9910009934868852906, gamma 0.11122232115471945070 (D 3.0095625, M 320, 22 nodes, sigma 8.99100, 4 threads, 3 iterations, correction 7.047e-22, residual 1.657e-28, wall 71,236 s, cpu 392%, peak 3.080 GB).
Newton |F| 4.588e-29 and 1.510e-27; compare step lam +1.792e-25. Saved state after the second Newton step: `d30095625_m320_h22_newton.npz` (sha256 42438022c74720f023e24835c78ae85a57451b7dd7db204aa8725adc13e006f4). Forecast scored in `forecast.md`.
