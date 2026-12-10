# Diagnosis of D 3.04315 and 3.04335 at M 512, and the pick (2026-12-10 18:30 UTC)

## What was diagnosed

Round 1 (I1231-mm5) kept no stalled M 512 state of either point: no `_fail` or `_ckpt` npz was pushed or is on disk.
The state diagnosed is the M 512 start of round 1's first Newton call (`tools/make_start.py`: the M 384 input resampled as
`highm_check.lift` does, planned from itself). Its |F| reproduces round 1's logged start (1.778e-6 and 1.782e-6 against
1.8e-6 in the logs). Round 1's first call at 3.04315 moved |F| from 1.78e-6 to 1.67e-6 only, so the stalled state's
residual should sit where the start's does; this was not checked on a stalled state.

Tools: `fail_tails.py` (main 8e42ee38) and `block_content.py` (I1231-macm3f/tools), build b99932915 with main's Python
tools (no `hp/src` difference matters for a residual; not tested). Controls: `block_content.py --selftest` all ok and
`--mutate=1` fires FAIL on fields a and c (`block_content_selftest.txt`); `fail_tails.py` on the converged M 384 state of
3.04335 reads "none" with its own ks and "horizon" with `--ks=60` (`fail_tails_control.txt`).

## Reading

| | 3.04315 | 3.04335 |
|---|---|---|
| max \|F\| | 1.78e-6 | 1.78e-6 |
| largest block | 5 of 0..21 (x 0.0025 .. 0.005) | 5 |
| block 0 (centre) | 2.0e-7 | 1.9e-7 |
| block 21 (horizon) | 3.5e-12 | 3.8e-12 |
| tail_c / tail_h | 4.4e-22 / 4.7e-65 | 8.0e-26 / 2.1e-65 |
| fail_tails reading | other | other |

- Blocks 0 to 6 hold the residual (2e-7 to 1.8e-6), falling to 1e-9 by block 14. The horizon block holds 1e-12 and
  both series tails are 1e-22 or smaller: it is not a series tail.
- In every block shown the residual is at harmonic 371 to 390 with all its squared amplitude above k = M/4: the Nyquist
  region of the M 384 input (an M 384 state resampled to 512 leaves no content above its own harmonics), not the 5e-7
  neighbourhood of a feature.
- That start residual does not set these two points apart. Converged neighbours start from the same 1.4e-6 to
  1.8e-6 (logs: 3.04355 1.8e-6, 3.04375 1.7e-6, 3.045 1.4e-6) and converge in 3 calls with lam 1. What differs is the
  first call's Newton step:

| D | start steps | first call lam | smallest pivot | max \|dz\| |
|---|---|---|---|---|
| 3.045 | 6087 | 1 | 4.3e-5 | 6.8e-3 |
| 3.04375 | 8258 | 1 | 4.3e-5 | 8.2e-3 |
| 3.04355 | 9336 | 1 | 4.3e-5 | 8.4e-3 |
| 3.04335 | 11114 | 0.5 | 3.4e-8 | 8.6e-3 |
| 3.04315 | 18369 | 0.0625 | 1.0e-9 | 6.0e-2 |

  (Round 1 logs.) The Jacobian's smallest pivot drops by 1e3 from 3.04355 to 3.04335 and by 1e4 more to 3.04315, and the
  step count of the plan doubles. That is a near-singular Jacobian (a mode crossing zero or a fold near D 3.0431), not a
  localized truncation.

## The pick

Neither cure. The horizon block holds 1e-12 of a 1.8e-6 residual, so a higher ks or a node at 0.9/0.95 has nothing to
fix. Block 0 holds 2e-7, 9x below block 5, and block 5 is not block 0, so a node at x0/2 does not address the largest
block either, and no reading ties the stall to block 0. The stall is the Jacobian's conditioning, which this diagnosis
did not locate (which block carries the small pivot, which mode). Per the order: stop and report; no lift was started.

## Prediction for the follow-up I would propose (not run)

One M 384 Newton step at each converged M 384 state of 3.04315, 3.04335, 3.04355 (3 x about 20 min, 5 threads) with the
smallest pivot and its block printed: predicted 3.04355 4e-5 (as at M 512), 3.04335 1e-6 to 1e-8, 3.04315 1e-8 to 1e-10.
If the M 384 pivots do not fall too, the near-singularity is born in the M 512 resample, not in the problem.
