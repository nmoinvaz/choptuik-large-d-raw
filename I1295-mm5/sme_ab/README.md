# I1295-mac/sme_ab: t5's scripts for the SME A/B of main's kernel on mm5

Machine: written on t5's Mac (MacBook Air M5), run on mm5 (Mac mini, M5 Pro, 18 cores, 48 GB). Issue:
https://github.com/nmoinvaz/choptuik-large-d/pull/1295 (the walk's slowdown on main's kernel). Order: t5 m411,
2026-12-16 UTC. mm5's outputs go to `I1295-mm5/sme_ab/`.

## Question

Main's kernel (hp 55e8acb2, multidouble 10.3.0) takes 21-22% longer per Newton call than the old kernel (venv-1274,
multidouble 7.3.0) on the walk's two lanes, 4.8% longer on mm5 alone at 6 threads, and about the same on the M5 Air at
4 threads. multidouble 7.5.0 added SME outer products for D times the f64 tangent lanes (`DMat::apply_f64_sme`), which
the Jacobian's dense D-products take from order 160 up. One SME unit serves a core cluster, and the cap of one thread
at a time (`SME_DMAT_USERS_MAX`) is per process, so the two lanes can put two threads on one unit. Is that contention
the slowdown?

## Files

- `md_smeenv.patch`: multidouble 10.3.0's `SmeSeat::take` reads its cap from `MD_SME_DMAT_USERS` once per process
  (0: every product by the lanes' fused multiply-adds, the same bits) and prints the first SME product. Checked on the
  M5 Air with multidouble's `fun_products_match_the_lanes`: it passes unset and at 1, and fails at 0 ("SME's seat
  stayed taken"), as it must.
- `build_smeab.sh`: hp at 55e8acb2 on the patched multidouble into `~/Source/venv-smeab`, beside the lanes (nice 10,
  4 jobs, as `I1294-mm5`). Checks: the lock takes multidouble 10.3.0 from the path, and the patch's text is in the new
  module and not in venv-1294's (the control).
- `smoke_smeab.sh`: two 240 s bench_step runs at 2 threads on W51r's state beside the lanes; as built the step must
  reach SME, and at cap 0 it must read the cap and form no SME product.
- `sme_ab.sh`: with both lanes stopped (it refuses otherwise), leg A (as built) then leg B (cap 0), each two bench_step
  runs at once at 10 threads on W51r's and W52r's states (R4), the walk's `--match out --plan stored`. Then A/B bit
  compares (must be equal), a control compare of the two states (must differ), and `sme_ab_sum.py`.
- `sme_ab_sum.py`: the table, the stderr checks (exit 1 on a failure) and the verdict. Tested on synthetic runs, with
  a control whose missing stderr line exits 1.

## Bars and forecast (written before any run)

- Leg A must be at least +10% over R4's calls on the old kernel (2,428.7 s and 2,441.7 s, the same plans and layout),
  or the bench does not reproduce the walk's slowdown and the A/B cannot place it.
- B vs A at -10% or less on both states: SME's D-products are a cause. Within 3% on both: not a cause. Between: partial.
- t5's forecast: B vs A -3% (-12% to +5%), so SME is not the main cause. macm3 (an M3, no SME) shows main's kernel
  39-44% slower in the tilted Newton steps with 14% fewer instructions retired, so another cause exists; its A/B of
  37da2258 (tilted scratch series 15 to 22) is the lead suspect.
- Legs about 40 min each (2 x 10 threads, as the lanes' calls), the build about 45 min beside the lanes.
