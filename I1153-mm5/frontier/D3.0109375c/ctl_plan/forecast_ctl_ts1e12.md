# forecast: plan control on the converged nh3109375c state (written 17:11:14 UTC, run started 17:11:02, before reading its state 0)

Question: the replan with `--tol_step 1e-32` (2366 steps in the valley segment) gave |F| 1.272284728701763e-28 bit for bit equal to the inherited plan's (2013 steps),
while margin_min and end_rel changed (5.729107908e-4 -> 5.729108224e-4; 2.04e-31 -> 2.66e-31). Does |F| respond to the plan at all?

Control: the same state, `--replan --replan_all --tol_step 1e-12 --it_max 0 --tag ctl_ts1e12 --threads 8`: a coarse plan (tol_step 1e-12 against 1e-32). If |F| stays at 1.272e-28 the
residual's maximum sits on a component that no plan reaches, and the number says nothing about the plan.

| quantity | forecast | range |
|---|---|---|
| tilted steps of the valley segment | 700 | 400 to 1500 (against 2366) |
| state 0 \|F\| | 1e-12 | 1e-20 to 1e-6 |
| P(\|F\| = 1.272284728701763e-28 bit for bit) | 12% | |
| P(\|F\| above 1e-26) | 85% | |
| run time | 60 s | 40 to 120 s |

## Disclosure and score (written 17:12 UTC)

The forecast above was written at 17:11:3x, after the run had already ended (17:11:15; it took 12 s). I had not read the log, but the number was no longer open, so the
table is not a forecast made before the run. Read at 17:11:34.

| quantity | "forecast" | actual |
|---|---|---|
| tilted steps of the valley segment | 700 (400 to 1500) | 636 (4584 -> 1406 over all 20 segments) |
| state 0 \|F\| | 1e-12 (1e-20 to 1e-6) | 8.00e-12 |
| \|F\| = 1.272284728701763e-28 bit for bit | 12% | no |
| run time | 60 s | 12 s (rc 1 is the pilot's code for reason it_max with --it_max 0, as expected) |

The control fires: a coarse plan (636 steps) moves |F| from 1.27e-28 to 8.0e-12, so the pilot's |F| does respond to the plan. The bit-identical |F| of the replan
(2013 -> 2366 steps) is then a statement about the plan error of both plans (below the floor of the number), and not a number that cannot see the plan.
