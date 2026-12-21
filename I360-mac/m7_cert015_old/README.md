# I360-mac/m7_cert015_old: corner_d2's new bar and the M = 7 sets check on the 0.2/0.3 path's stored boxes

Machine: MacBook Air (macOS, arm64), under `nice -n 10`; python-flint 0.9.0, FLINT 3.6.0. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/360. Companion of `I360-win2/m7_cert015/` (its step 5).

Inputs: the boxes and corner points of `I360-dh610/ord28/` (`data/A_M2_box_M7_{main,fallback,w0,chart,lin2}.json`,
`corner/M7_*.json`) and `solver/proof/data/A_M2_chart_M7.json`. Run from `solver/proof` of `wip/i360-cert015`.

- `cd2_<box>.log`: `review_360/corner_d2.py` at 9980ebe3, bar |FD − mid| ≤ 1e-6 rad. main 9.8e-10 and fallback 7.1e-9
  PASS (exit 0); w0 9.5e-4, chart 1.2e-4 and lin2 0.94 FAIL (exit 1) with every entry inside the enclosure, so the new
  bar fires on its own; `cd2_main_mid.log` (`--mutate=mid`) FAIL (exit 1).
- `sets_selftest_ord28.log`: `theorem_A_sets_M.py --M=7 --selftest` at a2a75f3c on the old main box against stage 4's
  ray centre and h (`I360-win2/m7_stage4`, the x and h of its ray.json): a test of the code, not a result. PASS
  (exit 0); the clean check holds and `centre` fails.
