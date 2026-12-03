# I1157-win2: the octo-double mode matrix at M 48 and its LU on the D 55 state, its checks and their costs

Machine: win2 (Intel Core Ultra 7 265K, 20 cores, Windows; 15 threads at below-normal priority beside #1098's job).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1157

State: `I238-macm3/D55/hp_data_after/modecount_state_D55.0351_M48_kf23.npz` (D 55.0351, M 48, kf 23, L 1153).
hp: branch `wip/i1157-mode-octo` (the commit is the first line of each log), multishoot 5.3.1, multisolver 0.3.1,
multidouble 6.4.0.

- `mode_o_check_agree.log`: `hp/mode_o_check.py --only agree` on the release build of multishoot 5.3.1 (agree passes;
  its JSON was lost to a serialization error since fixed). Each octo-double build took 748-987 s, 650-900 s of it on
  one core: rayon's default split left the run of centre-block columns to one thread.
- `mode_o_check_all_released_partial.log`: the full check on the same build, stopped by hand during the curve check
  for the rerun on the build below.
- `*_cols*`: the build against multishoot `perf/column-tasks` (52ccf5f, one rayon task per column), whose results are
  bit-identical (`bits_cols_*.log`: `hp/highm_check.py` ref, scaled and jets against the stored references, with the
  jets control). Each octo-double build takes about 150 s.
  - `mode_o_check_agree_cols.log`, `mode_o_check_agree.json`: agree on that build.
  - `mode_o_check_all_cols.log`, `mode_o_check_conjugate_control.json`: the full check whose solve control, the LU at
    the conjugate rate, did not fire.
  - `mode_o_check_all_cols2.log`, `mode_o_check_backward_error.json`: the same with the LU of the matrix built with the
    tangents swapped as the control, which did not fire either. The solve was gated on the backward error
    max |M x - b| / (max |M| max |x| n), which cannot see an error along the directions that M nearly annihilates:
    they dominate x (max |x| 3.7e27 for max |b| 3.5), and both wrong solutions left about 1e-15.
  - `mode_o_check_all_cols3.log`, `mode_o_check.json`: the full check with the solve gated on max |M x - b| / max |b|
    (at most 1e-90; the control more than 1e-6).
- `bits_*.log`: the same bit-identity checks on the release build of multishoot 5.3.1 (hp's bump to 5.3.1).
- `cores_released_agree_control.log`, `cores_cols_agree.log`: cores in use every 10 s (`process CPU seconds / 10`)
  during the release build's agree control build (two samplers interleaved, 1.0 core from 04:33 to 04:48 UTC) and
  during the patched build's agree (about 14.7 cores throughout).
