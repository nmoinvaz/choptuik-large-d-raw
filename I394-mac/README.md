# I394-mac: double-double Jacobian products in the RT solver, against the arb products

Machine: the coordinator's MacBook Air (Apple M5), shared with other jobs; 2 BLAS threads, arb on one core, nice 10.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/394

Start states are I105-mac/cont/cont_32x101_D19.5000 and D20.0000 (32x101); each run re-solves D 20 and takes the
linear-predictor step to D = 20.043653, as I105's continuation did.

Code: choptuik-large-d branch perf/i394-dd-products (wip/i394-dd-products 5fb5e465), solver/rt/rt_dd.py,
rt_run.py --prod, rt_mpsolve.py --selftest --prod dd. python-flint 0.9.0 (FLINT 3.6.0), multidouble 6.8.0's Python
package, numpy 2.5.4, scipy 1.18.1. The machine's load average was 5 to 167 during the runs.

Criteria, written before the runs (also in the scripts' docstrings): Delta of the dd run equals the arb run's to 1e-25;
the median dd Newton step takes at most half the median arb step (rt_dd.py --bench, one process, alternated); the
product check (rt_dd.py --check) passes with residual and product within 1e-27 relative of arb's, and its
--mutate=dropterm and --mutate=dxentry exit 1; the planted selftest with dd products passes 9.2's criteria and its
--mutate=dd_drop exits 1.

- arb/: rt_run.py with arb products (main's code before --prod, the same path as --prod arb): re-solve D 20, then the
  linear-predictor step to 20.043653. Exit 0.
- dd/: the same with --prod dd. Exit 0.
- mut/: the same with --mutate=prod_dropterm --it_max 4. Exit 1.
- roots/: rt_roots.py on arb/ and dd/'s D 20.0437 states (Delta_2 - Delta_1 +1.079e-29). Exit 0.
- check/: rt_dd.py --check on 32x101 and on 8x21 / 8x29 with horizon and centre rows, with the two mutations.
- bench/: rt_dd.py --bench at D 20.043653 (32x101, reps 2), its --mutate=same control on 16x41, and the D 60.5 probe
  from I145-mac's D 59 and 60 states (reps 1, --max_products 250).
- planted/: rt_mpsolve.py --selftest with --prod dd, --prod dd --mutate=dd_drop and --prod arb.
