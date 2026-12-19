# I1302-mm5: a third M' at W56 on the stretched grid, solved from the resampled start

Machine: mm5 (Mac mini M5 Pro, 6 performance and 12 efficiency cores, macOS), 6 threads, nice 10.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1302 (registered in comment 7859070810 before the run).

`w56r384/r384.sh`: a320w56 (raw `I1302-dh610/stage2/`) resampled to M' 384 by main's `hp/i1153/resample_tilted.py`
(the file must equal `I1302-mac-rs/rs384w56_D3.009156_M384.npz` byte for byte, sha256 1af1ffce...), a smoke call
(`pilot.py --it_max 0`), then `pilot.py` with stage 3's flags, cap 14 h, pass |F| <= 1e-20. Then
`resample_tilted.py a320w56 -> 384 --compare r384w56` for the fields' d(384, 320), against d(320, 256) in
`I1302-mac-rs/rs320w56.out`. Code main 07f42ab7 (`hp/` identical to 733c7da8); kernel `venv-prab-M` (abe5d47e,
main's bits). Predictions (information, not gates): |dDelta(384, 320)| <= 0.3 x 1.76e-9, and the fields' ratio
d(384, 320) / d(320, 256) <= 0.3 in p1, p[0] and m[0].
