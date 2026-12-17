# I1274-dh170/d30094375_m320_h22: gamma at D 3.0094375 on the walk state W47, M 320, 22 nodes

Machine: dh170 (i7-7700, 4 cores / 8 threads, 32 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), hc m453, 17 Dec 2026: gamma at D 3.0094375 on W47's state, M 320, 22 nodes. The recipe is `../d30095625_m320_h22/`'s unchanged (checks, `rule.py` cmp, `watch_newton.sh` and its stop rules,
`--newton 2 --compare`, block storage, stored plan, venv-m937, `nice -n 10`, 4 threads) except the state, D, paths and sigma.
sigma 9.01244 (t5: a quadratic in (ln(D-3), ln lam) over the lowest 6 M 320 readings, la.polyfit, lowest D 3.0095625; degree 2 and 3 over the lowest 5 to 10 give 9.01244 to 9.01244; at W43 the same fit was 1.1e-7 from the result).
Order 2 of the same message (#413, step 5 on x86-64) runs beside this job on one more thread, at nice 19; its folder is `../../I413-dh170/step5`.

## Input

`I1153-mm5/frontier/h22/W47/nh3094375h22w_D3.009438_M320.npz` at raw 938ed9d62 (extracted by `git show 938ed9d62:` after a fetch; kept out of this folder as `~/Source/i1274-scratch/in_W47_30094375h22.npz`).

- sha256 c6af596532f0d0e3b5b2ea11dd718c2d91d174b51feb93b7f1388b47f22a3c00 (1016278 bytes; t5 gave the prefix c6af596532f0d0e3 and 1016278 bytes: equal, checked 09:50 UTC 17 Dec)
- D 3.0094375, M 320, tilted chart (A 0.00145, kappa 5.5), 22 nodes, 5691 tilted steps in the stored plan (its own plan 2601 used 2431; W43's: 5691, 2545, 2431), converged at 4 steps, |F| 1.46e-27.
- Delta 2.0555481127053271188510704586082862384470057656291.

## Tool and settings

`hp/i1274/rii.py` from the worktree `choptuik-m937` (main 937cee01c), venv `venv-m937`, `nice -n 10`, `timeout 60h`, 4 threads.
Checks, each `--tilt --check_only --sigma 0`: `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`), then `rule.py`. Main run: `--tilt --storage block --plan stored --sigma 9.01244
--threads 4 --tol 1e-15 --max_it 16 --newton 2 --compare --save d30094375_m320_h22_newton.npz`.
Report: at the Newton gate and at the end.
