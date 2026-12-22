# I360-mac-capd: the CAPD second integrator of Theorem A(7), its kit and pilots (#360)

Machine: Mac (M5), CAPD 6.1.0 at 37057e58, 128-bit MPFR. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/360.

- `kit/`: the input of `solver/proof/capd_flow/pilot.sh` and `run_full.py` (branch `wip/i360-capd7`), with its own README.
- `kit/box_1e-28/`: the box path's start for X' (half-widths 1e-28 in A and omega), which the run on dh370 uses. `kit/box/` is the older, wider X', too wide for the
  Krawczyk test. X' lies inside the stored X by a factor of 1000 or more in every coordinate (checked in exact fractions).
  The centre is the same and the tilts agree to 9.6e-51 with the chart that the stored box names, `A_M2_chart_M7_r0.15_x0.15.json`; that chart also has a quadratic
  term, which X' leaves out and the check includes.
- `handoff.txt`: each stored set of the covering at M = 7 and 5, its error part against the box around it.
- `FORECASTS.md`: each run's bar and forecast, written before it, and its score.
- `m7_in/`, `m7/`: the covering's flows at M = 7. `row21_mp_k.log`: row 21, all 14 discs, 128 bits, with the scales;
  `row21_mp.log`: without them; `row21_double*.log`: double precision; `row21_mut_*.log`: the two controls;
  `row00_head_mp_k.log`: row 0's first discs; `ray1_mp.log`: the ray's first leg; `h1_*.log`: the ray's last leg, its set
  saved and loaded again, and row 21's first disc from it; `row21_frame_head.log`: the same disc with the framed start.
- `m5_in/`, `m5/`: M = 5. `leg1_mp.log`: the ray's first leg; `row17_mp_k.log`: row 17 from the box around the stored set
  (the miss); `row17_mp_frame.log`: from the set in its own frame. Stored inputs copied from `I38-macm3`, `I39-mac`.
- `width_rule/`: `run_full.py replay` on each of these logs, with its exit code; `m5_row17_box.txt` is the control.
- `m3_box/`: the box path at M = 3, where the zero is certified. `driver_m3/`: `run_full.py`'s box part on it.
- `m7_box/`, `box2/`: the box path's first leg at M = 7, over X' of 1e-20 and of 1e-28. `m7_scout/`: the whole path in
  double precision over X' of 1e-14, for the slopes.
- `inside/`: X' against the stored X (`box_test.py inside`), with the mutation. `charts.txt`: its tilts against every
  stored M = 7 chart file. `resave/`, `reload.txt`: saved sets loaded again.
- `stopped/`: runs stopped before any comparison, to change the settings.
