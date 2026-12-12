# Forecast, D 3.026, M 384 (rn384), sigma 7.3182, --newton 1 --compare (written 2026-12-12 17:26 UTC, before the main run; lane A, 10 threads)

Basis: sigma by the task's rule from D 3.04 and D 3.0425 (ln lam linear in ln(D-3), slope -0.2706). Chart check |F| 3.698e-13
(t5: the state is converged to 4.7e-15, the inward layout adds the rest). One mixed Newton step at M 320 took 5517 s on the
Mac Air (t5); M 384 against M 320 is about 1.6x. Block factor of D 3.0425 M 384 took 7753 s beside lane B's 8 threads.
Lane B runs D 3.011 M 320 (Newton, 8 threads) beside it. Guard 0.5.

| quantity | forecast | range |
|---|---|---|
| Newton step 1 seconds | 8000 s | 4500 to 13000 |
| \|F\| after Newton step 1 (bar below 1e-20) | 1e-24 | 1e-28 to 1e-20 |
| dDelta of Newton step 1 | 1e-13 | 1e-16 to 1e-10 |
| factor seconds | 7800 s | 6200 to 11500 |
| peak memory (max RSS) | 4.5 GB | 3.5 to 8 |
| steps | 4 | 3 to 7 |
| seconds per step | 70 s | 55 to 140 |
| whole run | 16500 s | 12500 to 26000 |
| lam | 7.32 | 7.0 to 7.7 |
| lam(after) - lam(before) | 1e-11 | 1e-15 to 1e-7 (either sign) |

Restarted 17:31 UTC on rii.py 8259d1c4 with `--save` by the coordinator's order; this forecast, sigma and bars are unchanged. The first start (17:26, ed15ac91) was stopped after 5 min in the first Newton step.
