# forecast, written 2026-12-23 21:50 UTC, before ~/out364y/run_all.sh (about 8 min, one process)
- counts, schwarz, holo, chain, domain, margins, close, break: exit 0 on the plain runs; exit 1 for every --mutate run except `slow` and `slow6` of `close`, which exit 1 here
  too (my close compares with the program's rho; the program's own `slow` passes).
- seg ratio 1.0003: mine above the stored gF and gC by 0.1 to 0.2 %, extrapolation to ratio 1 within 2e-4 of the stored: exit 0.
- G (sampled): below 57.28, near 20: exit 0. G_stored4: exit 1.
- Gball 96 to 97 at the last cell.

## scored (2026-12-23 22:00 UTC)
All exit codes as forecast (31 commands, `exits.txt`). seg: mine above the stored gF, gC by 0.11 to 0.15 %, extrapolated limits within 5e-5 (gF) and 1.3e-4 (gC): right. G sampled 19.9 to 20.25: right (near 20).
Gball 96.80 at the last cell: right. Not forecast and found: the program's `close` accepts seven large changes of unchecked inputs (exit 0 each); my `margins` give the factors.

## Gball K = 96, splitP = 2 (started 22:00 UTC, written 22:03, after the start: late)
Forecast: 33 min, one process; result between 55 and 70 (K = 192 without the split gave 70.7; zeroing P's radius gave 43 at a wide cell). A value below 57.3 would be an independent upper bound.

## scored: Gball K = 96, splitP = 2, cell [0.00773, 0.00855]: 58.22 (forecast 55 to 70: inside; time about 5 min against 33 forecast: the evaluations were faster than my 0.02 s).
Two more cells ([0.00699, 0.00773], [0.00632, 0.00699]) started 22:07 UTC, same settings: forecast 57.5 to 58.5 and 57 to 58, 6 min each.
