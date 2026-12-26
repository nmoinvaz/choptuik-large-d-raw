# I361-nk3-win2: the all-harmonics certificate of the third solution at D = infinity

Machine: desktop-pc (Windows, 20 cores, 95.5 GB), 6 BLAS threads; the `close` logs on a Mac (arm64).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

The run of proof/A_all_third.md section 5, code at commit 054831d5d, center `center/third_56.json` of I361-361nk3
(sha256 a96773da...).

| file | content |
|---|---|
| nk3run6.sh, logs/run.rc | the commands with their start and end times and exit codes |
| logs/inverse.log, verify.log | the approximate inverse, and the bounds Z, Y0 and the size of the inverse with the probe |
| third.json | the record `verify` wrote; its list of radii ended too early, so it says `ok: false` |
| logs/shift.log, ctl_inverse.log, third_56_record_shift.json, third_56_record_inverse.json | the two controls (their records do not carry the control's name inside) |
| logs/close_main.log, third_closed.json | the last step in exact fractions on third.json: it closes |
| logs/close_shift.log, close_inverse.log, close_grid.log, close_Y0.log | the same step on the controls' records, and its own two controls: none closes |

The approximate inverse (two matrices, 7.1 GB) is too large for this repository; `inverse` makes it again in 3 hours.
