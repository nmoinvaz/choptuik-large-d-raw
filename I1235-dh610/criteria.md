# I1235 on dh610: criteria and predictions (written 2026-12-09 16:55 UTC, before the control and before the run)

The criteria and the pass bar are dh170's (`I1235-dh170/criteria.md`, D 20000 result `D20000/result_1235.md`), unchanged except for the machine and D.
No row of delta_all.csv changes here (t5 decides).

## Premise (checked against the stored data)

| item | D 32000 |
|---|---|
| record | `I1098-dh610/ladder/D32000/tail` (dh610), row 3 of delta_all.csv, err 1.8e-25, err_tail 4.526e-26 |
| pending dDelta_full, record | h15 -8.494e-27; h17 -3.6765754e-26, h19 -3.6767253e-26, h21 -3.6767845e-26, h23 -3.6767334e-26 |
| err_tail terms | h15 8.494e-27 + h17-run 3.6768e-26 + rem 2.478e-32 = 4.526e-26 |
| GCR stops in the record | recurred rr: 3 products at h17 (pc kfreeze 17), 9 / 13 / 18 at h19 / h21 / h23 |
| start state | blob cb2ee794 (kfreeze 13, h15-h23 held, ks 32700), the state after h15's outer-0 step |
| record's own costs on dh610 (6 threads) | pc formation 13483, 12185, 11860 s at kfreeze 13; 24793 s at kfreeze 17; h23 solve 18 products in 12319 s (684 s per product) |

## What is run

`run_d32000.sh`: `form_s.py release_ls` of 63076f18 from the start state, `--harm 15,17,19,21,23 --joint 1 --kmax 23`, a new pc at kfreeze 23
(`--nk_pc=`), `--nk_true_tol 1e-30 --nk_judge_hexp 140 --nk_true_stall 3`, the rest as in dh170's command (HANDOVER_D32000.md), 8 threads, nice 10.
The step is logged and not taken. Then `trueres_d32000.sh` (forward 2^-210, central 2^-130, and the 1.001 scale control).

## Pass rule (can fail)

P. The solve ends with the judged true residual ratio rho (central 2^-140) at most 1e-20. A stop by the floor rule (`--nk_true_stall`) or at
the 25-product cap without it is "does not reach", reported with the last rho. Read by `check_1235.py run D32000`.

J. The judge's control, first, on this machine's own build (it also tests that this build reproduces dh170's judge):
`control_d10000.sh`, then `check_1235.py control`. J1: Seqt rho within 1e-6 relative of 6.6939867100689375e-3. J2: At rho at most 1e-30.
`check_1235.py control --mutate seqt0` and `--mutate at` must each exit 1. A failed control stops the task before D 32000 starts. If J1 misses
by more than 1e-6 but less than 1e-3, I report it and do not start.

## Predictions (written before the run; guesses, not derived)

Basis: dh170's D 20000 result (reaches, rho 3.7e-38 in 9 products and 3 judges; +1.402e-25 against the record's -1.861e-26; first product
+1.339e-25), its timings (pc 15913 s, GCR phase 6340 s, trueres 4400 s, peak 19.9 GiB at 8 threads, ks 20600) scaled by ks 32700/20600 = 1.59,
and dh610's own D 32000 record above.

1. Reaches (P): p 0.80. D 20000 reached with 9 products; the 20% is a weak direction at this size or a longer stall that the cap ends.
2. Sign of the converged joint pending dDelta: positive, p 0.65. At D 20000 the sign flipped; at D 10000 it kept its sign at 1/4.5 the size.
3. Value against the record's h17-run term (-3.6768e-26), in dh170's bins:
   - within 1%: p 0.08
   - between 1% and a factor 3 away: p 0.22
   - more than a factor 3 away or of the opposite sign: p 0.70
   Central guess +2.8e-25 (D 20000's +1.40e-25 times the record's own D 20000 to D 32000 ratio 1.98); half the probability inside +1.0e-25 to +6e-25.
4. First GCR product's dDelta within 10% of the converged one: p 0.60 (D 20000: 4.5%).
5. Products and judges to the stop: 9 products (7 to 13), 3 judges (2 to 4).
6. Time at 8 threads, beside #1153's 6 threads (20 threads in all):
   - pc 23 formation: 7.0 h (5.5 to 9.5); 25300 s on the linear-in-ks model, and dh610's kfreeze-17 pc took 6.9 h at 6 threads
   - GCR phase: 2.6 h (2.2 to 3.8): 640 s per forward product, 1260 s per judge pair, 9 products and 3 judges
   - `trueres`: 1.9 h (1.5 to 3)
   - the solve ends 9.6 h after its start; all in all 11.5 h (9 to 15), so the 14 h cap is hit with p 0.2
7. Memory: cgroup peak 28 GiB (22 to 34), page cache included; peak RSS of the main process plus workers 22 to 31 GiB. The linear model says 31.6 GiB;
   the record's 6-thread figure is 24.4 GiB. MemAvailable stays above 6 GB (no alert): p 0.85, given #1153's jobs beside it.
8. The x1.001 control reads rho 1.0e-3 at all three readings: p 0.90. The forward 2^-210 reading of step_final is above 1e-20: p 0.70 (D 20000: 1.2e-19).

## The err the row would carry (arithmetic on the record's terms, not a claim about which dDelta is right)

Let N = |joint pending dDelta|, err_tail(record) = 8.494e-27 (h15) + 3.6768e-26 (h17-run) + 2.478e-32 (rem) = 4.526e-26.
- Reading (a): err_tail = 8.494e-27 + N + 2.478e-32.
- Reading (b): err_tail = N + 2.478e-32 (the h15 term dropped, since the joint target includes harmonic 15).
- err(new) = err(record) - err_tail(record) + err_tail(new), with err(record) = 1.8e-25. The h15 term is not recomputed here (stated as a limit).
  `make_record_1235.py` of dh170 does this arithmetic for D 20000; I quote the same table and change no CSV.

## Not shown by this task

- Whether the h15 and rem terms are right; whether the step if taken would move Delta by the recomputed amount.
- That the judge is independent of the solve: they share `Jvp`, F and the state; they differ in step size (2^-140 central against 2^-210 forward) and in being a fresh product.
- One state, one pc, one system.

## Stop rules

- 14 h from `D32000/cap_start.txt`, the floor rule as in #1222. If the pc formation alone has not ended at 10 h I stop the run and report.
- Never more than 8 threads for this job; #1153 keeps its 6 threads.
- Memory: the watch alerts; I read `mem_alert.txt` at each check and tell t5 if it fires. Nothing is killed or stopped for memory.
