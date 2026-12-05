# I1161-mm5/rehearsal_D50000: the hats start flow rehearsed at D 50000's h15 (patch_hats, re-converge, release at outer 0)

Machine: mm5 (Mac mini M5 Pro, 10 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1161 (order 4, D 100000 hats).
Written 2026-12-05 07:37 UTC, before any step below ran. Code: `wip/i1161-hats` (hp/patch_hats.py, hats_resid.py, hats_reconverge.py), hp 16166226, site_A_d50k.

## What is rehearsed

D 50000's h13 end state (I1098-mm5/ladder/D50000/tail/release_ls_h13_D50000.0000.npz, the start the real h15 stage used) gets the
held-out hat for h15 (refit_d100000.csv, kind heldout, target_D 50000, pool <= 32000). Then:
1. patch_hats.py --k=15 --kind=heldout
2. hats_resid.py: the target |F| of stage 15's first outer step at the patched state
3. hats_reconverge.py K=15: the held system at the hat (release_ls's inner solve, nothing else)
4. hats_resid.py again
5. form_s.py release_ls --harm 15 --outer 1 --ddelta 1e-25: the stage from the re-converged state

Truth for the comparison: the k* re-converged h15 (I1098-mm5/ladder/D50000/kstar_r), the value the refit scored against. The stage-15
end state is not the truth: it stopped at the Delta floor with 3.0e-19 pending.

## Bars (fixed before the run; a number outside its bar is reported as a miss, not re-fit)

| step | quantity | prediction | bar |
|---|---|---|---|
| 1 | rel(state, hat) | 1.58964e-7 (CSV patch_vs_hat) | within 1e-3 of it; written hat vs CSV, other harmonics, outside arrays: 1e-100 |
| 2 | target \|F\| after the patch | 1.1488e-18 (measured on the patch earlier) | above 1e-48, so the patch alone is NOT a held solution |
| 3 | re-converge | converged in 2 to 4 NK steps | `converged` or `floor`, held harmonics moved <= 1e-40 |
| 4 | target \|F\| after the re-converge | about 1e-57 | <= 1e-48 (release_ls's tol) |
| 5a | stage 15 outer 0 | released at outer 0 by "residual and dDelta", no accepted step | pending \|dDelta\| <= 1e-25 (the cap) |
| 5b | dh at outer 0 | \|hat - kstar h15\| = 4.81389e-20 | within 3 eps of the hat: 3.9e-8 relative = 9.4e-19 |
| 5c | pending dDelta at outer 0 | G x dh = 6.81e-27 (G 1.41471e-7 from the real outer 0) | <= 7.6e-27 predicted, <= 1e-25 cap |
| 5d | released h15 against the k* h15 | relative 1.98563e-9 (truth_err) | HIT within eps 1.307e-8, WATCH within 3 eps |

A HIT in 5b/5d with 5c above its bar would say the G of the re-converged state differs from the old outer 0's, and is reported.

## Addition at 2026-12-05 07:40 UTC, before step 3 ended (the old inner solve's record read: tail/rls.log lines 40-41, release_ls.jsonl h15 outer 0)

- The old stage's inner solve took 2 NK steps: |F| 3.90e-18 -> 7.39e-36 -> 1.16e-67 (the held value had moved by dh = 3.90e-18). The
  re-converge here starts from a shift of 3.83e-18 and is predicted to take 2 steps to below 1e-60.
- The old target |F| over the harmonic step is a fixed ratio, sigma = F/dh = 4.88e-57 / 3.90e-18 = 1.25e-39 (h15 outer 1: 1.4e-39, h17
  outer 0: 6.3e-40). A re-converged state's target |F| at outer 0 is then sigma x |hat - kstar h15| = 6.0e-59 (bar: within a factor
  10, 6e-60 to 6e-58; the 1e-48 above is the stage's own gate, not the prediction). The old outer 1's 3.0e-19 left after a step of
  3.90e-18 (7.7%) is the target step's inexactness, so the dh at outer 0 is read to about 8%: prediction 4.81e-20 within 15%
  (4.1e-20 to 5.5e-20), pending 6.8e-27 within 15%.

## Result, steps 1 to 4 (2026-12-05 09:54 UTC; step 5 is running; every number is in `run.log`, `reconverge.log`, `resid_*.log`)

| step | measured | bar | verdict |
|---|---|---|---|
| 1 | written hats vs the CSV 2.14e-134, other harmonics moved 3.13e-134, outside arrays unchanged | 1e-100 | HIT |
| 2 | target \|F\| after the patch 1.148793e-18 | above 1e-48 | HIT (the patch alone is not a held solution) |
| 3 | converged in 2 NK steps (\|F\| 1.15e-18 -> 7.22e-36 -> 6.75e-68; 3530.5 s and 3846.1 s, 7644 s), held harmonics moved 9.71e-91 | 2 to 4 steps, moved <= 1e-40 | HIT |
| 4 | target \|F\| after the re-converge 6.129431e-59 | about 6.0e-59 within x10, gate <= 1e-48 | HIT (1.02 times the prediction) |

The re-converge and its gate took 7907 s (step 2's end to step 4's end), 2.2 h at D 50000 on mm5 at 10 threads; `ev_hats.py` scales it.
Step 5 (the release; bars 5a to 5d) follows in its own section.

`h13_hat15.npz` was written by `patch_hats.py` blob eb5798d6 (the scripts' hashes are in `run.log`'s first line), which holds the hat at
60 digits. The branch's script, blob 070e5445, holds it at 160. Rerun on the same inputs it gives a state whose arrays differ from the
rehearsal's by at most 6.4e-73 in any entry (`cmp_npz.py`, `cmp_patch160.log`), below the re-converge's 1e-60 floor; the rehearsal was
not rerun.
