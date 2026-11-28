#1111 stage 2 at k_c 127, D 23.0 on macm3: the root without the near-solution ladder (`ell_orth.py root`), R2 against chord035, runner t5-macm3 (MacBook Air M3), 2026-11-28 19:25 UTC. Raw: `I1111-macm3-s2/`, raw-data commit f029a4563.

**At floors 3e-5, 1e-5 and 1e-4 neither state has a root in (0.095, 0.150): 18 of 18 (state, lambda_ref, floor) cases are nosign over the bracket, and on the 22 sub-brackets of 0.0025 f changes sign never (bar 2: FAIL, nothing to compare). At floor 3e-5 the gap is rho_next / rho_at_cut = 5.0 (R2) and 4.9 (chord035) at lambda_ref lo, against the bar 100: no clean gap. The control, floor 0 (det M), fires: 0.1178200586 and 0.1275926398 (bar 3 PASS). Bar 1 passed.**

### Roots by floor and lambda_ref (`ell_orth.py root ... 23.0 0.095 0.150 --interp=0.094:0.151:9 --b12=rust --tol=1e-10`, bracket (0.095, 0.150); lambda_ref lo = 0.095, hi = 0.150)

| state | lambda_ref | floor | root | status | dropped | rho_at_cut | rho_next | bracket width | evals | seconds |
|---|---|---|---|---|---|---|---|---|---|---|
| R2 | lo | 0.0001 | - | nosign | 120 | 2.29e-05 | 1.15e-04 | 5.5e-02 | 2 | 1.7 |
| R2 | lo | 3e-05 | - | nosign | 120 | 2.29e-05 | 1.15e-04 | 5.5e-02 | 2 | 2.2 |
| R2 | lo | 1e-05 | - | nosign | 118 | 3.84e-06 | 1.66e-05 | 5.5e-02 | 2 | 1.8 |
| R2 | lo | 1e-06 | 0.1086248407 | tol | 115 | 8.89e-07 | 1.26e-06 | 5.9e-11 | 21 | 3.5 |
| R2 | lo | 0 | 0.1178200586 | tol | 0 | - | 8.06e-10 | 6.1e-11 | 28 | 5.2 |
| R2 | 0.1225 | 0.0001 | - | nosign | 120 | 2.29e-05 | 1.29e-04 | 5.5e-02 | 2 | 1.7 |
| R2 | 0.1225 | 3e-05 | - | nosign | 120 | 2.29e-05 | 1.29e-04 | 5.5e-02 | 2 | 1.7 |
| R2 | 0.1225 | 1e-05 | - | nosign | 118 | 4.46e-06 | 2.12e-05 | 5.5e-02 | 2 | 1.7 |
| R2 | 0.1225 | 1e-06 | 0.0968732687 | tol | 115 | 8.95e-07 | 1.18e-06 | 9.5e-11 | 18 | 3.2 |
| R2 | 0.1225 | 0 | 0.1178166838 | tol | 0 | - | 4.79e-11 | 5.0e-11 | 20 | 4.2 |
| R2 | hi | 0.0001 | - | nosign | 120 | 2.29e-05 | 1.38e-04 | 5.5e-02 | 2 | 1.8 |
| R2 | hi | 3e-05 | - | nosign | 120 | 2.29e-05 | 1.38e-04 | 5.5e-02 | 2 | 1.7 |
| R2 | hi | 1e-05 | - | nosign | 118 | 4.73e-06 | 2.15e-05 | 5.5e-02 | 2 | 1.8 |
| R2 | hi | 1e-06 | 0.0975982693 | tol | 115 | 8.92e-07 | 1.15e-06 | 8.4e-11 | 17 | 3.3 |
| R2 | hi | 0 | 0.1178235227 | tol | 0 | - | 1.68e-10 | 5.0e-11 | 18 | 4.0 |
| chord035 | lo | 0.0001 | - | nosign | 120 | 2.26e-05 | 1.11e-04 | 5.5e-02 | 2 | 1.6 |
| chord035 | lo | 3e-05 | - | nosign | 120 | 2.26e-05 | 1.11e-04 | 5.5e-02 | 2 | 1.8 |
| chord035 | lo | 1e-05 | - | nosign | 118 | 3.76e-06 | 1.71e-05 | 5.5e-02 | 2 | 1.7 |
| chord035 | lo | 1e-06 | 0.1122095888 | tol | 115 | 8.95e-07 | 1.20e-06 | 6.0e-11 | 14 | 2.8 |
| chord035 | lo | 0 | 0.1275926398 | tol | 0 | - | 1.61e-10 | 8.1e-11 | 18 | 3.8 |
| chord035 | 0.1225 | 0.0001 | - | nosign | 120 | 2.27e-05 | 1.20e-04 | 5.5e-02 | 2 | 1.7 |
| chord035 | 0.1225 | 3e-05 | - | nosign | 120 | 2.27e-05 | 1.20e-04 | 5.5e-02 | 2 | 1.7 |
| chord035 | 0.1225 | 1e-05 | - | nosign | 118 | 4.19e-06 | 2.11e-05 | 5.5e-02 | 2 | 1.7 |
| chord035 | 0.1225 | 1e-06 | 0.0965731883 | tol | 115 | 9.18e-07 | 1.13e-06 | 5.0e-11 | 10 | 2.4 |
| chord035 | 0.1225 | 0 | 0.1275905353 | tol | 0 | - | 1.29e-11 | 5.0e-11 | 22 | 4.4 |
| chord035 | hi | 0.0001 | - | nosign | 120 | 2.27e-05 | 1.29e-04 | 5.5e-02 | 2 | 1.8 |
| chord035 | hi | 3e-05 | - | nosign | 120 | 2.27e-05 | 1.29e-04 | 5.5e-02 | 2 | 1.7 |
| chord035 | hi | 1e-05 | - | nosign | 118 | 4.47e-06 | 2.14e-05 | 5.5e-02 | 2 | 1.8 |
| chord035 | hi | 1e-06 | 0.0976743073 | tol | 115 | 9.22e-07 | 1.09e-06 | 8.7e-11 | 15 | 3.1 |
| chord035 | hi | 0 | 0.1275885142 | tol | 0 | - | 2.80e-11 | 8.4e-11 | 21 | 4.4 |

### Spread of the root over lambda_ref, at each floor (R2, chord035), and the two states' difference

| floor | R2 spread over lambda_ref | chord035 spread | R2 - chord035 at lambda_ref lo | at 0.1225 | at hi |
|---|---|---|---|---|---|
| 0.0001 | - | - | - | - | - |
| 3e-05 | - | - | - | - | - |
| 1e-05 | - | - | - | - | - |
| 1e-06 | 1.18e-02 | 1.56e-02 | -3.585e-03 | 3.001e-04 | -7.604e-05 |
| 0 | 6.84e-06 | 4.13e-06 | -9.773e-03 | -9.774e-03 | -9.765e-03 |

### Bars

| bar | value | verdict |
|---|---|---|
| 1: interpolation check <= 1e-12 at every block | max over the 13 blocks: R2 5.70e-15, chord035 4.90e-15; exits {'r2_orth': 4, 'ch035_orth': 4} | **PASS** |
| 2: abs(root R2 - root chord035) <= 1e-5 at floor 3e-5, lambda_ref lo | no difference to take: nosign over (0.095, 0.150), and 0 (R2) and 0 (chord035) sign changes of f over the 22 sub-brackets of 0.0025 at lambda_ref lo | **FAIL** |
| 3: control, floor 0 (det M), differs by more than 1e-5, or nosign | 0.1178200586 vs 0.1275926398 (statuses tol, tol); difference 9.773e-03 | **PASS (fires)** |
| 4: R2, floor 3e-5: a clean gap is rho_next / rho_at_cut >= 100 with the floor between them (k_c 55: 1.09e-6, 7.73e-4, ratio 710; t5's correction of 18:09 UTC) | rho_at_cut 2.295e-05, rho_next 1.150e-04, ratio 5.0, 120 dropped | **NO clean gap: a finding** |
| 4: chord035, floor 3e-5: a clean gap is rho_next / rho_at_cut >= 100 with the floor between them (k_c 55: 1.09e-6, 7.73e-4, ratio 710; t5's correction of 18:09 UTC) | rho_at_cut 2.265e-05, rho_next 1.106e-04, ratio 4.9, 120 dropped | **NO clean gap: a finding** |
| 5: floors with nosign, rerun over a sub-bracket | 18 of the full-bracket roots are nosign (floors 3e-5, 1e-5, 1e-4 at every lambda_ref, both states) | rerun: 0 of 18 (state, lambda_ref, floor) cases show a sign change on the 22 sub-brackets |

### Reruns over sub-brackets (bar 5; `run_sub.sh`: 22 sub-brackets of 0.0025 tiling (0.095, 0.150), floors 3e-5, 1e-5, 1e-4 and 0 as the control, lambda_ref 0.095, 0.1225, 0.15)

| state | lambda_ref | floor | sign of f at the 23 grid points 0.095, 0.0975, ... 0.150 | sign changes | roots found | ln abs f, min to max | grid points with two signs |
|---|---|---|---|---|---|---|---|
| R2 | lo | 0.0001 | `+++++++++++++++++++++++` | 0 | - | -241.81 to -241.12 | 0 |
| R2 | lo | 3e-05 | `+++++++++++++++++++++++` | 0 | - | -241.81 to -241.12 | 0 |
| R2 | lo | 1e-05 | `-----------------------` | 0 | - | -268.46 to -268.01 | 0 |
| R2 | lo | 0 | `++++++++++-------------` | 1 | 0.1178181354 | -2642.48 to -2636.10 | 0 |
| R2 | 0.1225 | 0.0001 | `-----------------------` | 0 | - | -242.53 to -239.96 | 0 |
| R2 | 0.1225 | 3e-05 | `-----------------------` | 0 | - | -242.53 to -239.96 | 0 |
| R2 | 0.1225 | 1e-05 | `-----------------------` | 0 | - | -267.92 to -264.97 | 0 |
| R2 | 0.1225 | 0 | `++++++++++-------------` | 1 | 0.1178172651 | -2642.49 to -2636.10 | 0 |
| R2 | hi | 0.0001 | `-----------------------` | 0 | - | -242.98 to -239.94 | 0 |
| R2 | hi | 3e-05 | `-----------------------` | 0 | - | -242.98 to -239.94 | 0 |
| R2 | hi | 1e-05 | `-----------------------` | 0 | - | -268.51 to -264.95 | 0 |
| R2 | hi | 0 | `----------+++++++++++++` | 1 | 0.1178229943 | -2642.47 to -2636.10 | 0 |
| chord035 | lo | 0.0001 | `+++++++++++++++++++++++` | 0 | - | -241.79 to -241.28 | 0 |
| chord035 | lo | 3e-05 | `+++++++++++++++++++++++` | 0 | - | -241.79 to -241.28 | 0 |
| chord035 | lo | 1e-05 | `-----------------------` | 0 | - | -268.35 to -267.87 | 0 |
| chord035 | lo | 0 | `++++++++++++++---------` | 1 | 0.1275880974 | -2646.85 to -2637.69 | 0 |
| chord035 | 0.1225 | 0.0001 | `+++++++++++++++++++++++` | 0 | - | -242.57 to -239.98 | 0 |
| chord035 | 0.1225 | 3e-05 | `+++++++++++++++++++++++` | 0 | - | -242.57 to -239.98 | 0 |
| chord035 | 0.1225 | 1e-05 | `+++++++++++++++++++++++` | 0 | - | -267.71 to -264.96 | 0 |
| chord035 | 0.1225 | 0 | `++++++++++++++---------` | 1 | 0.1275940127 | -2646.69 to -2637.69 | 0 |
| chord035 | hi | 0.0001 | `-----------------------` | 0 | - | -243.10 to -239.96 | 0 |
| chord035 | hi | 3e-05 | `-----------------------` | 0 | - | -243.10 to -239.96 | 0 |
| chord035 | hi | 1e-05 | `-----------------------` | 0 | - | -268.27 to -264.94 | 0 |
| chord035 | hi | 0 | `--------------+++++++++` | 1 | 0.1275856820 | -2646.97 to -2637.69 | 0 |

Control (floor 0 = det M): the sub-bracket root against the full-bracket root at the same lambda_ref

| state | lambda_ref | full bracket | sub-brackets | difference |
|---|---|---|---|---|
| R2 | lo | 0.1178200586 | 0.1178181354 | 1.92e-06 |
| R2 | 0.1225 | 0.1178166838 | 0.1178172651 | 5.81e-07 |
| R2 | hi | 0.1178235227 | 0.1178229943 | 5.28e-07 |
| chord035 | lo | 0.1275926398 | 0.1275880974 | 4.54e-06 |
| chord035 | 0.1225 | 0.1275905353 | 0.1275940127 | 3.48e-06 |
| chord035 | hi | 0.1275885142 | 0.1275856820 | 2.83e-06 |

At floor 0 each of the six (state, lambda_ref) scans changes sign once, between the grid points [(0.1175, 0.12)] (R2) and [(0.1275, 0.13)] (chord035), and nowhere else. The roots of the two runs (full bracket, sub-brackets) at the same lambda_ref differ by 5.3e-07 to 4.5e-06 (different Brent paths), against the states' own difference of 9.773e-03.

### rho_max(k) at floor 3e-5: where its steps are

| state | lambda_ref | values of rho_max(k) | k at the cut (dropped) | rho_at_cut | rho_next | ratio at the cut | largest ratio of neighbours (k, from to) |
|---|---|---|---|---|---|---|---|
| R2 | lo | 124, from 8.06e-10 to 3.34e-03 | 120 | 2.295e-05 | 1.150e-04 | 5.0 | 20.2 (k 122 to 123, 1.65e-04 to 3.34e-03) |
| R2 | 0.1225 | 124, from 4.79e-11 to 3.13e-03 | 120 | 2.293e-05 | 1.294e-04 | 5.6 | 39.7 (k 1 to 2, 4.79e-11 to 1.90e-09) |
| R2 | hi | 124, from 1.68e-10 to 3.09e-03 | 120 | 2.292e-05 | 1.375e-04 | 6.0 | 19.3 (k 122 to 123, 1.59e-04 to 3.07e-03) |
| chord035 | lo | 124, from 1.61e-10 to 3.32e-03 | 120 | 2.265e-05 | 1.106e-04 | 4.9 | 20.1 (k 122 to 123, 1.65e-04 to 3.32e-03) |
| chord035 | 0.1225 | 124, from 1.29e-11 to 3.12e-03 | 120 | 2.273e-05 | 1.205e-04 | 5.3 | 67.4 (k 1 to 2, 1.29e-11 to 8.68e-10) |
| chord035 | hi | 124, from 2.80e-11 to 3.08e-03 | 120 | 2.272e-05 | 1.295e-04 | 5.7 | 34.6 (k 1 to 2, 2.80e-11 to 9.70e-10) |

### Notes

- Floor 1e-6 lies inside the near-solution band (rho_at_cut 8.89e-07 to 9.22e-07, rho_next 1.09e-06 to 1.26e-06): its roots exist and scatter over lambda_ref by 1.18e-02 (R2) and 1.56e-02 (chord035), so no root of the reduced f is stable here.
- The exits are 4 (a nosign root is not tol), so exit 4 stands for r2_orth, ch035_orth and every sub-bracket run; none is exit 3 (no refusal).
- Bar 5 names no sub-bracket. I tiled (0.095, 0.150) in 22 sub-brackets of 0.0025 (`run_sub.sh`, new; `ell_orth.py` unchanged) with the same interpolation, cache, tag, pins and tolerance; lambda_ref are the numbers 0.095, 0.1225, 0.15 (as the full-bracket run's lo, 0.1225, hi, so P is the same), floors 3e-5, 1e-5, 1e-4 and 0 (added as the control for the scan).
- Bar 4 is the ratio test of t5's 18:09 UTC correction (set before any k_c 127 gap number existed). The absolute bar of the order would also fail (rho_at_cut 2.3e-05 > 1e-6).

### What ran

`~/Source/choptuik-1111s2` at 8cdfa90b (`ell_orth.py` blob 2003c4e0; wip/i1111-stage2's tip 604c7ee8 changes the docstring only), venv `venv-macm3-1058b` with ellrs `neon accelerate`. R2 `I1101-dh170/in/sol_l1kc127k035w2_D23.0000.npy` (25ba3a91, record 9111bfca) and chord035 `I1110-macm3/sol_chord035_D23.0000.npy` (205b6a90, map 3bed6d4d; 8351 steps), both `pin` matched. The two jobs ran at once (RAYON_NUM_THREADS=2, ELL_ORTH_B12_THREADS=2, OPENBLAS and vecLib 1 thread, nice 10, caffeinate, 18000 s cap): r2_orth 17:18:26 to 19:11:11 UTC exit 4, ch035_orth 17:18:26 to 19:11:11 UTC exit 4. The bar 5 scans r2_sub and ch035_sub ran at once, 1 BLAS thread each, from 19:12:48 to 19:24:01 UTC (about 30 s per sub-bracket). `selftest` exit 0 and `--mutate=keepall`, `cutplus`, `lref` each exit 1 (`selftest*.log`). The block cache (about 0.4 GB each) stays local in `~/Source/I1111s2-local/c127`. Nothing was pushed or posted from this Mac.
