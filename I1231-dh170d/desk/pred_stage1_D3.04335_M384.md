# desk/pred_stage1: D 3.04335 at M 384 on the tilted chart (written 2026-12-10 19:35 UTC, before any solve)

## Premise checks
- Input: I343-win2/states/lowD343_D3.043350_M384.npz, plain chart, meta has D 3.04335, M 384, 21 nodes (kt 36, kc 100, ks 250), no `iv`
  (so pilot.py plans on the true chart and tilts it, as dh610 did for 3.04315). Delta in the state 2.4332179889888024 (lo -6.3e-17).
  Copied from `git show origin/main:` and cmp'd equal; `git hash-object` a122ed723d51336a4272279e7f92c7a73de7b121 = the tree blob.
- Plain row (I343-win2/leg2.jsonl): Delta(384) 2.4332179889888024, Delta(320) - Delta(384) change -9.636e-11, |F| 2.3e-28 at M 384 (5 calls,
  3600 s each on win2).
- dh610's D 3.04315 M 384 run for scale (I1153-dh610/pilot/pilot_D3.043150_M384.log/json): start |F| 1.11e-7, 4 calls to the floor
  (|F| 3.7e-14, 9.7e-26, 1.5e-28, 1.5e-28 = floor), 1512 tilted steps, 10294 s on 10 threads of dh610 (i7-12700), peak RSS 3190 MB.
- t5: the plain chart cannot lift M 512 at 3.04335 (smallest pivot 3.4e-8, mm5d/desk/diagnosis_and_pick.md); mm5 does 3.04315 the same way.

## Predictions
1. Start |F| on the tilted chart: 1.1e-7 (range 3e-8 to 5e-7), as dh610's 3.04315 start (the x-chart M 384 state costs 1e-7 on the
   tilted chart).
2. Newton calls to converge: 4 (range 3 to 5), ending by the floor rule at |F| about 1.5e-28 (the tol 1e-28 is not reached; mm5's/dh610's
   floor is 1.4e-28 to 1.5e-27). |F| after call 1: 4e-14 (1e-14 to 1e-12). No floor_cut stop (90 percent).
3. Wall per call on dh170: 8 ks (5 to 14 ks) at 8 threads. Basis: dh610's 2.55 ks per call at 10 threads of an i7-12700 (1512 tilted
   steps, 1.7 s/step); dh170's own M 384 plain call (D 3.125, 602 steps) cost 9.8 s/step at 8 threads, 5.8x dh610's per step, but that
   was a different driver, so I take a ratio of 3 to 5 on dh610's per-step time. Whole stage 4 calls about 9 h (range 6 to 14 h): it can
   pass the 10 h cap. I report after call 1 with the measured wall, and say if the cap will be reached.
4. Peak memory (RSS): 3.5 GB (3.0 to 5 GB), as dh610's 3.19 GB (limit 16 GB). CPU 700 to 800 percent.
5. Delta(tilted M 384) - Delta(plain M 384): 1e-15 in size (|x| < 5e-15), t5's "about 1e-15". dh610's 3.04315 had 2e-15 against the dd
   table. A difference above 1e-14 would be reported as a discrepancy.

## Run (started 19:48:59 UTC, unit i1231d-s384, 8 threads, nice 10, flags as in README)
- 19:49:41 start: |F| 3.26e-9 (prediction 1: 1.1e-7, range 3e-8 to 5e-7: MISS, 9x below the range's floor; the plain state is a converged
  M 384 solution at 2.3e-28, so the tilted chart costs only 3e-9 here, against 1.1e-7 for dh610's x-chart state at 3.04315), 909 tilted
  steps (7102 in x; dh610's 1512), margin 1.169e-3, min(c-x) 1.29e-5, Delta 2.4332179889888024 (-6.31e-17) as stored.
- With 909 steps instead of 1512 the wall per call should scale to about 0.6 of prediction 3 (4.8 ks, range 3 to 8 ks); not a change of the
  prediction, a note for reading call 1.
