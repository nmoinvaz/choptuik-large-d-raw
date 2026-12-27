# I361-361s2box: a box in e = 1/(D - 2) for the second echoing solution

surface-laptop-4. https://github.com/nmoinvaz/choptuik-large-d/issues/361

- `commands_box10002.md`: the commands for the box [0, 1/10000], to be run on other machines.
- `forecast.md`: the forecasts and their scores. `logs/`: the run logs.
- `reach/`: centers solved to 1e-10 at larger e, for `second_box_reach_361.py`.
- `forecast/`: the centers the forecast used (D = 10002 and the three nodes of the K = 3 box).
  `forecast/c3_1.json` is the center at D = 20002.
- `point/c20002.json`: the center `nk_point.py` saved when D = 20002 closed (`logs/point20002_full.log`).
- `planted/`: a planted box record for `nk_box_join_point.py`. `scripts/`: one-off probes and the job runner.

Code: branch `wip/i361-second-box` of the main repository.
- `box10002/`: samples 4, 5, 22 and 24 of 27 of the box [0, 1/10000] were made here (the rest: last section) with `1b30b671c`, fingerprint
  `b8665a82f5ca919a` (`logs/box_s*.log`, jobs `scripts/j_box*.txt`, fingerprint `scripts/tag.py`).
- `box10002/s27_26center.npz`, `s27_26inverse0.npz`: the box's two controls at node 26 (`logs/box_s26*.log`, estimates
  before the start from `scripts/forecast26.py`, `logs/forecast26.log`).
  Score of those estimates: `center` R 2.01e4 (said 2e4, right), near 7.0e6 (said 1.6e8, wrong: 23 times too large);
  `inverse0` near 1.66e8 (said 1.7e8, right), R 3.82e-17 (said 3.8e-17, right).

## The closed box

- `box10002/`: all 27 samples, H frozen above the power 210, and `poly.json.xz`, the center polynomial. The others were made
  on dh610-fedora (i7-12700) and desktop-pc with the same commit and fingerprint. The inverses (2.1 GB) are not stored: the
  program makes them again from the center.
- `box10002_f300/`: the same samples with tau and the ellipse bounds formed again at the power 300 by `nk_box_tau.py`.
- `join/n210/`: the join at 210, which does not close. `join/n300/`: the join at 300, which closes, and its controls;
  `join/n300/j300b/`: the same join with the check that refuses mixed samples (`mix.log`).
- `join/controls/`: the controls at 210 and the test that the inverses commute with the reflection (`xsym_*.log`).
- `tau/`: logs of `nk_box_tau.py` for every sample, its controls (`xa.log`, `power.log`, `f300_13_freeze.log`) and the scripts.
- `logs_dh610/`: the centers (`c?.log`), the inverses (`x?.log`), the polynomial and the scripts that made the samples.
- `code_join/`: `nk_box.py`, `nk_point.py` and `nk_fixed.py` of commit 1b30b671c.
- `light_cone/`: the light cone over the box, made on dh610-fedora. `base2`: `cone_range.py`; `rbase`: the second program,
  `review_cone_range.py`. The others are controls or float comparisons, named by their `--mutate`; `rfloat` and `rfloatnc`
  stopped at 60 powers and were repeated with 100 as `rf_ok` and `rf_nochange`. `rnotail` passes on purpose: the change is
  seen by `rf_notail`. The center of the first solution's box (`box1p`) is in the folder of that box.

Result: [proof/A_all_second_box.md](https://github.com/nmoinvaz/choptuik-large-d/blob/main/proof/A_all_second_box.md).
