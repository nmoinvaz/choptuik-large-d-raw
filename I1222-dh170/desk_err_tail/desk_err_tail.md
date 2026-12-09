# I1222-dh170/desk_err_tail: err_tail of every ladder row, its solve, its stop, what is stored, the cost to recompute

Desk task of t5's order after Amendment 4 (9 Dec 2026 03:53 UTC, cap 45 min, no runs). Machine dh170. Source: `hp/data/delta_all.csv` of
code-repo origin/main adadcbfa (2545 rows). Raw tree: `choptuik-large-d-raw-push` at origin/main. The full table is `desk_table.csv`
(164 rows, risk order); the scripts are `tail_terms.py`, `desk_table.py`, `finish_table.py` (they read `~/scratch1222/desk/`).

## What was counted

No row carries err_kind `err_tail` literally. The rows with an err_tail term are the 164 `direct` rows whose err_kind is `ladder err_sum (...)`:
err = err_sum = err_resid + err_tail + err_xcheck_* + measured terms (`hp/ladder_record.py:200`).
`err_tail = pend_sum + rem` (`hp/ladder_record.py:138`): pend_sum is the pending first-order dDelta of each release solve, the steps not taken (a run of
harmonics released at once counts once, at its largest); rem is the geometric remainder c_k r/(1-r) from the last two released changes.
The 196 `ladder fit` rows (far points' equivalent: D 250 to 20000 ladder fit, E = F_t max(h, s)) carry no err_tail of their own. The fit weights
each of its 22 records by err_sum (`hp/ladder_fit.py:57`), so they depend on the err_tail of those 22 records, D 10000 and D 20000 among them.

Check: err_tail was rebuilt from each row's release log and per-harmonic changes: 162 of 164 reproduce to 0.2%. D 50000 reproduces by hand (record: h21
pending 1.51e-28 from the #1146 h19 fix's first records + remainder 8.12e-27 from the h17 and h19 changes); D 1414 has no release log in the raw tree.

## Which solve, which stop

| class | rows | solve its err_tail came from | stop |
|---|---|---|---|
| GCR (Newton-Krylov tail) | 4: D 10000, 20000, 32000, 50000 | the GCR solve of the dominant release (`nk.jsonl`) | recurred rr (eta 1e-26). Every one predates 63076f18 (Nov 30 to Dec 4), so none stopped on a true residual |
| qq-LU (dense Jacobian) | 159: D 74 to 8000, checks, pilots | `form_s.py release_ls` with `--jac qq`: a direct qd/dd LU step (`qj_step`) | no iterative stop. A step taken is judged by the next outer's true F. A pending (not taken) step is never measured |
| unknown | 1: D 1414 | no release log in the raw tree | |

In the qq-LU rows 62 are pending-dominant and 97 remainder-dominant. A remainder rests on changes of steps that were taken, and the next outer's true F
checks those, so those rows carry the weaker risk. In 140 of the 159, the pending part is under 1% of err_sum.

## GCR rows (the ones the order named)

| D | err | err_tail | err_tail / err | dominant term | solve | products, rr | pc used | central jvp | pc stored | state stored |
|---|---|---|---|---|---|---|---|---|---|---|
| 10000 | 4.4e-26 | 2.236e-26 | 0.51 | h21 pending 2.2359e-26 (h17 to h23 all within 7e-6 of it) | h21 outer 0 target | 13, 9.2e-33 | kfreeze 17 | yes | h13 to h23 (git), I1098-dh170/ladder/D10000/tail_a | yes |
| 20000 | 5.5e-26 | 2.298e-26 | 0.42 | h17 pending 1.8608e-26 (h19, h21, h23 within 4e-4) | h17 outer 0 target | 3, 1.1e-32 | kfreeze 17 (fresh for h17, stale for h19 to h23) | no (forward) | h13 to h23 (git), I1098-mm5/ladder/D20000/tail_nk | yes |
| 32000 | 1.8e-25 | 4.526e-26 | 0.25 | h21 pending 3.6768e-26 (h17 to h23 within 6e-5) | h21 outer 0 target | 13, 2.5e-33 | kfreeze 17 | yes | h13 to h23 (git), I1098-dh610/ladder/D32000/tail | yes |
| 50000 | 2.2e-25 | 8.267e-27 | 0.04 | remainder 8.12e-27 from the h17 and h19 changes (h21 pending 1.5e-28) | h19 outer 0 target (taken step) | 5, 2.4e-32 | kfreeze 19 (fresh) | yes | h19 to h23 (git), I1098-mm5/ladder/D50000/tail and I1146-mm5/h19fix2 | yes |

D 10000 has been recomputed (Amendment 4): the converged pending dDelta is -4.9587e-27 against the record's -2.2359e-26. The record's solves all
agree with each other to 7e-6 while sharing one stalled iterate (true rho 6.7e-3), so agreement between a row's release solves does not show convergence.
If the pending part were replaced by R-At's, D 10000's err would go from 4.4e-26 to about 2.6e-26 (smaller, not larger). This is arithmetic on the
record's terms, not a claim about which dDelta is right.

## Predicted wall time of an R-At-style recomputation on dh170

R-At-style = a GCR solve with a pc at kfreeze 23 and the true-residual stop, then the true-residual recompute. Model, all linear in ks from D 10000
(one dh170 measurement; mm5's pc formation per ks is flat from D 20000 to 50000 after a thread correction; the product time is not checked across D):

| part | cost on dh170 |
|---|---|
| R-At run with stored pc (6 products, 2 judges, trueres) | 70 min x ks/10600 (measured at D 10000) |
| form a pc at kfreeze 23 | 0.60 s x ks (6324 to 6840 s at D 10000) |
| qq-LU row: form J again, 4 products, trueres pair | 0.71 s x ks |

| D | ks | predicted | note |
|---|---|---|---|
| 10000 | 10600 | 70 min | the pc 23 exists in `I1222-dh170` (local, `*_pc.npz` not pushed) |
| 20000 | 20600 | 5.7 h | pc 23 formed first (3.4 h of it) |
| 32000 | 32700 | 9.1 h | 5.4 h of it the pc |
| 50000 | 50600 | 14.0 h | 8.5 h of it the pc. Not run on dh170 at this D. Memory unknown (31 GB; the build was on mm5) |

The model is good to a factor of 2 at best. For the qq-LU rows it totals 33.7 h over 159 rows, 19.3 h of that in the 125 rows below D 216, whose err_tail
is under 14% of err (median 5e-6) and cannot move their err.

## Risk order

Order key: class GCR first (D 10000 first, as the row known to move), then by the pending part's share of err_sum; then the qq-LU rows by the same share.
An unconverged step can move err either way: the pending term would come out too small or too large. Only a recomputation says which.

| rank | D | err | err_tail | pending part / err | stop | predicted |
|---|---|---|---|---|---|---|
| 1 | 10000 | 4.4e-26 | 2.24e-26 | 0.51 | recurred rr, stalled (shown) | 70 min |
| 2 | 20000 | 5.5e-26 | 2.30e-26 | 0.42 | recurred rr; forward jvp | 5.7 h |
| 3 | 32000 | 1.8e-25 | 4.53e-26 | 0.25 | recurred rr | 9.1 h |
| 4 | 50000 | 2.2e-25 | 8.3e-27 | 0.00 | recurred rr, fresh pcs, steps verified by the next F | 14.0 h |
| 5 | 300 | 1.7e-25 | 9.4e-26 | 0.56 | direct LU, step not measured | 6 min |
| 6 | 3214 | 1.3e-25 | 8.6e-26 | 0.51 | same | 44 min |
| 7 | 4628 | 1.5e-25 | 9.2e-26 | 0.49 | same | 62 min |
| 8 | 622 | 1.6e-25 | 1.2e-25 | 0.30 | same | 14 min |
| 9 | 1291 | 7.8e-26 | 5.0e-26 | 0.17 | same | 28 min |
| 10 | 250 | 2.1e-25 | 2.1e-25 | 0.15 | same | 5 min |
| 11 | 747 | 7.3e-26 | 6.6e-26 | 0.12 | same | 16 min |

Ranks 12 to 163: pending part under 10% of err (140 of the qq rows under 1%); the list is in `desk_table.csv`. D 1414 is unranked.

## Not shown

- Which of the GCR rows' pending values are wrong. D 10000's is shown to have stalled; the others have the same signs (pc 17 reused to h23, 13 to 18
  products, rr at 1e-32 to 3e-33) and a recompute would settle them.
- That a qq-LU step is accurate. A direct qd LU is backward stable, but the step's residual was never measured for a pending term. No qq-LU step has been
  checked by a true residual.
- The cost model beyond D 10000.
- D 100000 (I1098-win2/ladder/D100000, pc files in git) is not in delta_all.csv, so it is not in the table.
