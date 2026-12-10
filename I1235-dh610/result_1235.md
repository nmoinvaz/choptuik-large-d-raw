# I1235 on dh610: D 32000 on the true residual (hp 63076f18)

Clock: 2026-12-10 08:23 UTC (corrected from 08:25, a guess). Machine dh610 (i7-12700, 62 GB), 8 threads beside #1153's jobs. Solve unit `i1235d32` 2026-12-09 19:10 to 2026-12-10 05:02 UTC (35540 s, rc 0); `trueres` unit `i1235tr` 05:02:22 to 08:21:48 UTC (rc 0). No row of delta_all.csv changed.

The solve reaches. Its joint pending dDelta is **+2.3133e-25**, against the record's h17-run term **−3.6768e-26** (ratio −6.29, the sign flips, as at D 20000). `check_1235.py run D32000` passes P (`D32000/check.txt`). With the judged rho set to 1e-10 in a copy of nk.jsonl it fails and exits 1 (the mutation control).

| item | value |
|---|---|
| judge control at D 10000 (before the run) | Seqt reads 6.6939867100689375e-3 bit for bit, At 2.05e-35; both mutations fail (`control/check_all.txt`) |
| pc 23 formation | 16837 s (4.7 h; predicted 7.0 h); GCR 10 products, 3 judges |
| judged true rho (j 7, 9, 10) | 4.00e-20, 1.36e-27, **3.68e-36** (pass bar 1e-20) |
| `trueres` of the final iterate: central 2^-140 / 2^-130 / forward 2^-210 | 3.684e-36 / 3.721e-36 / 5.78e-20 |
| control, step × 1.001 | rho 1.000e-3 at all three; dDelta 2.31557e-25 (+1.0e-3 relative) |
| converged dDelta (products 5 to 10 agree to 7e-13 relative; 8 to 10 identical) | +2.313252895491712e-25; the first product (res 0.029) is +2.0441e-25, 11.6% below |
| wall, peak memory | solve 35540 s (cap 14 h from 19:10), `trueres` 11966 s; cgroup peak 26.68e6 kB = 25.4 GiB (`mem.log`, no `mem_alert.txt`) |

The forward 2^-210 reading is 5.8e-20, above 1e-20 (dh170's D 20000: 1.2e-19). The criteria fixed the central judge as the pass reading, so P passes; the forward number is the limit of that pass.

The err the row would carry, arithmetic on the record's terms (err 1.8e-25, err_tail 4.526e-26 = h15 8.494e-27 + h17-run 3.6768e-26 + rem 2.478e-32):

| reading | err_tail | err | tail share |
|---|---|---|---|
| record | 4.526e-26 | 1.800e-25 | 0.251 |
| (a) h17-run term replaced by the joint's | 2.398e-25 | 3.746e-25 | 0.640 |
| (b) h15 term dropped, joint's alone | 2.313e-25 | 3.661e-25 | 0.632 |

Shown: at this state a solve that reaches 3.7e-36 gives +2.31e-25, and the recorded recurred-rr solves gave −3.68e-26. Not shown: which value the row should carry (t5's call); whether the taken h15 step was accurate; the h15 pending term (not recomputed). The judge shares Jvp, F and the state with the solve; it differs in step size (2^-140 central against 2^-210 forward) and in being a fresh product. Judge 7 read 4.0e-20 while the recurred rr was 1.1e-32: the recurred rr is not the true residual here either (the recurred value is 3.6e8 times smaller).

## Predictions of criteria.md, scored

| # | prediction | outcome | score |
|---|---|---|---|
| 1 | reaches (P), p 0.80 | reaches, rho 3.68e-36 | hit |
| 2 | joint dDelta positive, p 0.65 | +2.3133e-25 | hit |
| 3 | value against the h17-run term: more than a factor 3 away or opposite sign, p 0.70; central +2.8e-25; half the mass in +1.0e-25 to +6e-25 | opposite sign, +2.31e-25 | hit (bin and range; central guess 17% high) |
| 4 | first product within 10% of the converged one, p 0.60 | 11.6% | miss, narrowly |
| 5 | 9 products (7 to 13), 3 judges (2 to 4) | 10 products, 3 judges | hit |
| 6 | pc 23 formation 7.0 h (5.5 to 9.5) | 4.7 h | miss (fast) |
| 6 | GCR phase 2.6 h (2.2 to 3.8) | 5.1 h (18374 s, judges included) | miss (slow; a product took 1300 s and a judge 1790 to 2650 s, against 640 and 630 predicted) |
| 6 | `trueres` 1.9 h (1.5 to 3) | 3.3 h | miss (slow) |
| 6 | solve ends 9.6 h after its start; all in all 11.5 h (9 to 15); 14 h cap hit with p 0.2 | solve 9.9 h; all in all 13.2 h; cap not hit | hit |
| 7 | cgroup peak 28 GiB (22 to 34); MemAvailable above 6 GB, p 0.85 | 25.4 GiB; no alert | hit |
| 8 | x1.001 control reads 1.0e-3 at all three, p 0.90 | 1.000e-3 at all three | hit |
| 8 | forward 2^-210 reading above 1e-20, p 0.70 | 5.78e-20 | hit |

Raw `I1235-dh610`: `D32000/{nk.jsonl,release_ls.jsonl,trueres.jsonl,trueres.log,check.txt,mem.log}`, `control/`, `criteria.md`, this file. The `*_pc.npz` and checkpoint files stay off the repository.
