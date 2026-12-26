# I1326-s8-dh170: solution 8 at every D, states, logs and scripts of the first part (stopped at 05:19 UTC 26 Dec)

Machine: dh170-fedora (Linux x86-64, load 18 to 25 on 8 cores). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch wip/i1326-s8 (solver of e6704cab8). Report: REPORT.md. How to go on: RESUME.md. Forecasts and scores: forecast.md.

## Finished rows (converged, residual under 1e-20 at the last step)

| file or folder | D | M | J | Delta |
|---|---|---|---|---|
| nodes_one/s8_D2668.2_M41_J170 | 2668.2 | 41 | 170 | 1.091075841327 |
| nodes_one/s8_D682.33_M41_J170 | 682.33 | 41 | 170 | 1.135691845580 |
| nodes_one/s8_D314.917_M41_J170 | 314.917 | 41 | 170 | 1.205538857748 |
| nodes_one/s8_D67.2623_M41_J210 | 67.2623 | 41 | 210 | 1.693462368310 |
| grid_inf/ (12 states, M 25 to 49 by J 170 to 250) | inf | 25 to 49 | 170 to 250 | M 41: 1.075719255585 |
| grid_56/ (M 25 by J 170, 210, 250; M 33 and 41 at J 210) | 56 | 25 to 41 | 170 to 250 | M 41 J 210: 1.823764004266 |
| ctl/s8_inf_M33_J170 | inf | 33 | 170 | 1.0757192307 (control) |

`nodes_one/nodes.csv` lists the node rows (solution,D,kind,Delta,M,J,a,M_step,J_step,seconds); none has an M step yet.
The row of D 67.2623 was added by hand after its log line; its M 49 solve was killed unfinished, so its M step is unmeasured.
D 186.746 (M 41 J 170) was killed at 87 min, no state. `nodes_hi_p0`, `nodes_hi_p1`: older J 130 solves (inf M 33 and 41; 2668.2 M 33), not nodes.
`walk/` holds the start states (M 25 J 210) the nodes were guessed from; the inf file there is the solved grid state.
`scripts/`: build.sh, shape.py, gridjob.sh, chain.sh, nodes.py, nodes2.py (hardcoded dh170 paths).
