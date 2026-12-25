# I361-box4-win2: box certificate for D = 200 to 299.6 (range 4), its records and logs

Machine: win2 (NATHAN-PC, desktop-pc), 24-25 December 2026. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

`nk_box.py join` closes on [21/6250, 1/198] of e = 1/(D - 2): `box4-join.log` (exit 0). Both controls exit 1: `box4-join-center.log`,
`box4-join-inverse0.log`. One solution with the third range at e = 21/6250: `box34-join.log` (exit 0; `--mutate=shift`, `box34-join-shift.log`, exit 1).
Delta against the full solver and the single-D certificates: `box4-compare.log` (225 rows, 0 outside; shifted, `box4-compare-shift.log`, exit 1).
The second program's intervals on D 240.1 to 299.6 (`nk_box_second.py`, I361-box-lower-macm3 and I361-box-lower2-macm3): Delta's enclosures meet at
every shared D, `meet.py`, `box4-meet.log` (exit 0; `--mutate=shift`, `box4-meet-shift.log`, exit 1). `nk_box_probe.py spot` on range 4:
`spot.log` (exit 0), `--mutate=half` in `spot-half.log` (exit 1), rows in `probe_spot*.csv`.
The code is solver/inner_conv at 127a62bd8, the record is `solver/inner_conv/data/nk_box4.json` on wip/i361-box4 of the code repository.

- `box4_join_inputs.tar.xz`: poly.json and the 55 samples `s55_<i>.npz` at dN 170, with the copies and end samples of the two controls.
- `box4_centres.tar.xz`: the 12 centers `c<k>.json`, the walk in D from D = infinity (`center/`), and the point certificate at D = 200.
- `box3_rebuilt.tar.xz`: the third range's polynomial, rebuilt from its 10 centers computed again, for the join at e = 21/6250.
- `logs_and_scripts.tar.xz`: every run's log and exit code, the queue, the runner and helper scripts, the forecasts, the frozen code, and the
  first gate at dN 30 and dN 110, which failed.
- `SHA256SUMS`: every packed file, and `X.npy` and `X0.npy` to `X11.npy` (the inverses, 1.17 GB each set), which are not stored. `VERSIONS`.

The join refuses samples whose tag does not match, and the tag hashes `X.npy`. To run the join again, make `X.npy` with the inverse and poly
commands in `solver/inner_conv/nk_box_record.py`'s docstring from the stored centers; a float64 inverse on another machine may differ in its last
bits, and then the samples have to be made again.
