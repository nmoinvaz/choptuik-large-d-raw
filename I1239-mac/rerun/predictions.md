# Rerun after the rebase onto main (0c3698db6: #1247 merged, multidouble 7.3.0, multishoot 7.1.0, multisolver 0.5.1)

Written before the build. The stack's hp/src/python.rs, hp/python and scripts are byte-identical to the first run's;
only the crates changed (multidouble 7.3.0: "StaircaseLu over P parameters, P = 1 the same bits as before"; multishoot
7.1.0: the staircase storage factored with several globals). Predictions: every result as in the first run.
- pr10 circle exit 0, mutate_arg exit 1; pr9 series exit 0 bit for bit, mutate_kappa exit 1.
- pr6 subspace exit 1 with the same failures (sine floor in dd, pair splits in qd), mutate_lu exit 1.
- pr7 predict exit 1 on tangent_q only, mutate_ulp and mutate_kappa exit 1.
- pr5 deflated exit 0 (dDelta 0), mutate_delta exit 1.
- pr4 lm exit 1 on far only (the Python loop's stall), delta within the bound; mutate_jac and mutate_state exit 1;
  pinned_route: auto solves F = 0 on the PinnedSolver, py F = c.
