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
- `box10002/`: samples 4, 5, 22 and 24 of 27 of the box [0, 1/10000], made here with `1b30b671c`, fingerprint
  `b8665a82f5ca919a` (`logs/box_s*.log`, jobs `scripts/j_box*.txt`, fingerprint `scripts/tag.py`).
- `box10002/s27_26center.npz`, `s27_26inverse0.npz`: the box's two controls at node 26 (`logs/box_s26*.log`, estimates
  before the start from `scripts/forecast26.py`, `logs/forecast26.log`).
  Score of those estimates: `center` R 2.01e4 (said 2e4, right), near 7.0e6 (said 1.6e8, wrong: 23 times too large);
  `inverse0` near 1.66e8 (said 1.7e8, right), R 3.82e-17 (said 3.8e-17, right).
