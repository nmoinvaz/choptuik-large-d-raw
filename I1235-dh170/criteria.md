# I1235 criteria (written 2026-12-09 04:1x UTC, before any run)

Order of t5 (hc, 9 Dec): recompute D 20000's pending step on the true residual (R-At recipe, new pc 23), then D 32000 after a
memory pilot. Caps 8 h (D 20000) and 14 h (D 32000), at most 8 threads, nice 10, post on #1235 when D 20000 ends, no CSV change.
The qq rows and D 100000's joint release are not part of this task.

## Premise (checked against the stored data)

| item | D 20000 | D 32000 |
|---|---|---|
| record | `I1098-mm5/ladder/D20000/tail_nk` (mm5, hp 16166226) | `I1098-dh610/ladder/D32000/tail` (dh610) |
| row of delta_all.csv (rank, err, err_tail) | 2, 5.5e-26, 2.298e-26 | 3, 1.8e-25, 4.526e-26 |
| sequence | h13 two steps, h15 outer 0 step taken (dDelta -2.88e-25), h15 outer 1 released, h17 to h23 released at outer 0, all with no step | h13 three steps, h15 outer 0 step taken (-5.38e-25), h15 outer 1 released, h17 to h23 released at outer 0, no step |
| pending dDelta_full | h15 -4.373e-27; h17 -1.8607970e-26, h19 -1.8602118e-26, h21 -1.8596040e-26, h23 -1.8606329e-26 | h15 -8.494e-27; h17 -3.6765754e-26, h19 -3.6767253e-26, h21 -3.6767845e-26, h23 -3.6767334e-26 |
| err_tail terms | h15 pending 4.373e-27 + h17-run pending 1.8608e-26 + rem 7.0e-33 = 2.2981e-26 | h15 8.494e-27 + h17-run 3.6768e-26 + rem 2.5e-32 = 4.526e-26 |
| GCR stops | recurred rr, 1.1e-32 after 3 products (h17, a pc formed at kfreeze 17 just before), 9 / 13 / 18 products at h19 / h21 / h23 on that pc; h15's solves on the h13 pc (20 products, rr 2.6e-32) | recurred rr, 13 products at the dominant solve (pc kfreeze 17, central) |
| start state for the recompute | `release_ls_h15_D20000.0000_step.npz` (kfreeze 13, h15-h23 held; state after h15's outer-0 step; git blob 0936f74402ff). Its z arrays equal those of the h15 and h17 states bit for bit, which are the states the sequential h15 outer 1 and h17-h23 solves started from | `release_ls_h15_D32000.0000_step.npz` (same role; blob and array equality checked before that run) |

The start state is the exact analogue of D 10000's h13 state in #1222: kfreeze 13 solved, h15-h23 free in the target (kfreeze 23). The
joint target at this state is the system of the sequential h23 solve (same state, same unknowns). So the joint run's pending dDelta is
to be compared with the recorded h23 value, as C2 was in #1222.

## What is run (D 20000)

`form_s.py release_ls` of hp `63076f18` (wip/i1222, `--nk_true_tol`), from the state above, `--harm 15,17,19,21,23 --joint 1 --kmax 23`,
`--jac qd --jac_by 15:qq,...,23:qq --res od --inner nk --target nk --nk_pc=` (a new pc at kfreeze 23, formed at the first step),
`--tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --threads 8 --outer 1 --inner_chord 0 --nk_long 1 --nk_central 0 --nk_step_tol 1e-12
--nk_max 25 --nk_cap_s 0 --nk_stall 0 --nk_true_tol 1e-30 --nk_judge_hexp 140 --nk_true_stall 3` (the flags of #1222's R-At), under
`nice -n 10`, in a transient user unit with `MemoryMax=26G MemorySwapMax=0` (the unit is killed, not the machine). The step is logged
and not taken. The `*_pc.npz` is not pushed. After the solve: `trueres` on its step_final at 2^-210 forward and 2^-130 central, and
at a 1.001 scale (the judge's control at this D), as in #1222's segment 1.

Smoke: the flags with a fresh pc and the joint were exercised at D 300 in #1222 (`smoke_d300_a4`, S2), not at D 20000. Nothing new in
the code path.

## Pass rule (can fail)

P. The solve ends with the judged true residual ratio rho (central 2^-140, relative to |F|'s own norm as in #1222) at most 1e-20. A
solve that stops by the floor rule (`--nk_true_stall`, the judged residual cut by less than 10x over 3 judges) or on the 25-product cap
without it is the outcome "does not reach", reported with the last rho, as in #1222's R-seqt. Reaching is the result that licenses a
value; the 1e-30 stop of the code is stricter and is the usual exit.

J. The judge's control (below), run first. A failed control stops the task before D 20000 starts.

## The judge's control, first (D 10000, ~15 min)

`form_s_nk.py trueres` of hp 63076f18 on the stored iterates of #1222, central 2^-140, state blob 00374a43:

| item | file | stored (`I1222-dh170/trueres.jsonl`) | pass |
|---|---|---|---|
| Seqt | `R_seqt/step_final.npz` | rho 6.6939867100689375e-3 | within 1e-6 relative of the stored value (the same code and iterate; expected bit-identical) |
| At | `R_At/step_final.npz` | rho 2.0462582199366585e-35 | at most 1e-30 |

It can fail: a judge that read Seqt below 1e-20 (the old recurred residual would) or At above 1e-30 fails it. `check_1235.py --mutate
seqt0` (Seqt reads 1e-35) and `--mutate at` (At reads 6.7e-3) must each exit 1 on the stored data, and `check_1235.py` with no mutation exits 0
only when both pass.

## Predictions (written before the run; guesses, not derived)

1. Reaches (P): p = 0.85. D 10000 reached in 6 products and 2 judges with a fresh pc 23 (rho 2.0e-35). The 15% is the case where the
   h15-h23 joint target at D 20000 has a weak direction the stale 17-pc missed that the fresh 23-pc does not remove either.
2. If it reaches, the joint pending dDelta against the recorded h23 -1.8606329e-26:
   - within 1% (the record was right): p = 0.40. The h17 solve had a pc formed at kfreeze 17 just before it and ended in 3 products, a
     smaller sign of a stall than D 10000's 22 products at 6.7e-3, but D 10000's own solves also agreed to 7e-6 and were wrong.
   - between 1% and a factor 3 away: p = 0.25.
   - more than a factor 3 away (as D 10000's 4.5x): p = 0.35. The direction at D 10000 was a smaller converged magnitude (-4.96e-27
     against -2.24e-26); no prediction on the sign of the change here.
3. Time on dh170: pc formation 3.4 h (0.60 s x ks, ks 20600: 12400 s), the GCR phase 70 min x 20600/10600 = 2.3 h at 8 threads (forward
   2^-210 products 90 s each, the judge's central 2^-140 pair 180 s), `trueres` 40 min. About 6.4 h in all; the model is good to a factor
   of 2, so the cap 8 h can be hit. If the pc formation alone has not ended at 6.5 h the run is stopped and reported.
4. Memory: the D 10000 run peaked at a cgroup 12.18 GB (page cache included) at ks 10600. Linear in ks gives 23.7 GB at D 20000, past
   the 26G guard only with cache counted; the RSS (sampled per minute into `mem.log`) is expected between 12 and 20 GB.

## The err the row would carry (arithmetic on the record's terms, not a claim about which dDelta is right)

Let N = |joint pending dDelta| and err_tail(record) = 4.373e-27 (h15) + 1.8608e-26 (h17-run) + 7.0e-33 (rem) = 2.2981e-26.
- Reading (a), the record's own rule with the one term replaced: err_tail(a) = 4.373e-27 + N + 7.0e-33.
- Reading (b), the h15 term dropped because the joint target includes harmonic 15: err_tail(b) = N + 7.0e-33.
- err_sum(new) = err_sum(record) - err_tail(record) + err_tail(new). The h15 term (-4.373e-27) comes from a stale-pc solve of the same class
  (kfreeze-13 pc, 20 products, rr 2.6e-32) and is not recomputed here: stated as a limit. Both readings are quoted; the row's err is not
  changed in the CSV (t5).

## Not shown by this task

- Whether the h15 term, and the rem term, are right. Whether D 20000's step if TAKEN would move Delta by the recomputed amount (the
  step is first order and not taken, as in #1222).
- That a stalled recurred stop and a true-residual stop agree on a different system; this is one system, one state, one pc.
- The judge and `trueres` share `Jvp`, F and the state with the solve, so they are not independent of the solve's operator; they
  differ in the step size (2^-140 central against the solve's 2^-210 forward) and in being a fresh product on the final iterate.

## Stop rules

- D 20000: 8 h from its release_ls start (cap file `D20000/cap_start.txt`), the floor rule per step as in #1222. The run script refuses
  to start unless `systemctl --user is-active i1231-lift` prints `inactive` and the control passed.
- D 32000: 14 h, the same rules, only after (i) D 20000's post, (ii) the memory pilot below passes.
- Never more than 8 threads; one job at a time.

## D 32000 memory pilot (its criteria; run after D 20000 ends)

The record's own figures: dh610, 6 threads, ks 32700: cgroup peak 24.43 GB, peak RSS 20.73 GB over the first 3 h (the pc formation)
(`I1119-mac/step4/far/issue_far_points.md`). On dh170 at 8 threads the thread-linked part is larger. Pilot = the first 30 minutes
of the real D 32000 command under `MemoryMax=26G MemorySwapMax=0` and the RSS sampler, with D 20000's measured RSS (peak, per ks and thread)
as the model. Go: peak RSS in the pilot window at most 24 GB and no growth over the last 10 minutes beyond 2%; the model's peak at
ks 32700 (D 20000's measured peak x 32700/20600) at most 26 GB. No go: either fails; then the task stops and reports, with the model and
the measurement. A pilot cannot see a peak later than its window (the GCR phase); the unit's MemoryMax kills the job, not the
machine, if one comes. A restart-free pilot (the run continues past its window) is what is used.
Predictions D 32000: reaches p 0.75 (the pc formation is 5.8 h on this machine, the GCR phase about 4 h with the central judge), value
in the same three bins as above with the same weights, wall 9.1 h (factor 2), RSS between 18 and 26 GB.
