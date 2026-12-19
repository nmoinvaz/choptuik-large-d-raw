# I1302-mac-rs: resamples of W56's converged stretched-grid states to another M′ (the tool for #1302 stage 3's extra-M checks)

Machine: the coordinator's Mac (MacBook Air M5, macOS 27). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1302

Code: `hp/i1153/resample_tilted.py` on branch `wip/i1302-resample` of the code repository at 719b0c67 (25414a4a
cherry-picked onto main 2a69c102, then its stretched-grid mode). Run from `hp/`, `nice -n 10`, one process. Python is
`~/venv-314` (3.14.7, numpy 2.5.4, mpmath 1.3.0, multidouble's Python package 6.8.0). Its compiled hpkernel is the
build of 2026-11-08, older than main's `hpkernel/driver.py`; `resample_z`'s exact path is pure Python, so `hpkernel` is
imported from a scratch folder holding main's `driver.py` and `__init__.py` beside that build's `_hpkernel` module. No
kernel call is made (the chart's premise is checked by the Python form of `model::tilt_hp_mismatch`). The exact path's
output does not depend on the platform (#1179).

Inputs, copied with `git show origin/main:<path>` from `I1302-dh610/stage2/` at 1cf330b14 or later (not committed here):

| state | sha256 |
|---|---|
| `a320w56_D3.009156_M320.npz` | 69f381d664fd7884fd65ede9c76d9b7d1ef2b4b42635f9b262682f2476ad1928 |
| `a256w56_D3.009156_M256.npz` | 97203fd5f2d08bbefa5e6d5dcccb6ba0116d86b9fe28436ebb0ad640c5e828a5 |

Both are converged (|F| 6.3e-28 and 6.8e-28) on the arctan map s0 1.94, L 0.42, with rechart.py's smooth chart.

## Runs and what each must print (written before the first real run)

The bars are the docstring's at 719b0c67. Each run's output is `<name>.out`; a resample that passes writes `<name>.npz`
and `<name>.json`, one that fails writes `<name>_fail.json` only.

1. `--selftest`: exit 0, `selftest passed (mutate none)`; every planted case passes.
2. `--selftest --mutate X` for X in parity, delta, chart, numpy, theta, map, hardcut: each exit 1, `selftest FAILED`,
   with every case it applies to failing.
3. `rs384w56`: a320w56 to M 384. Exit 0, `RESAMPLE yes`. R1 pass (map [1.94, 0.42] bit for bit, map_planned dropped);
   R2 pass, with hp_mismatch_old and hp_mismatch_new of order 1e-13 (stage 1's rechart record read the same chart at
   6.8e-14 and 8.2e-14 in its own normalization), bar 1e-10; band_tail_info above 1e-12 (the content of h(g(s)) in s
   above harmonic 80, information: why the uniform grid's premise does not carry over); R3 truth_bad 0; R4 trip at most
   8 ulp; R5 at most 2 u_b.
4. `rs320w56`: a256w56 to M 320 with `--compare` a320w56. Exit 0, `RESAMPLE yes`, every gate as in 3. The compare
   lines are information, not a bar: the fields differ by the two solves' truncation (G1 read |Δ(A320) − Δ(A256)| =
   1.762e-9), so `compare Delta` prints +1.7618e-09; h and h′ of both states are the same chart evaluated at their own
   angles (map_start.py), so their difference is the M′ 256 interpolation error of h(g(s)), expected below 1e-12 of max|h|.
5. `rs384to320w56`: the output of 3 back to M 320 with `--compare` a320w56 (the round trip on the file). Exit 0; R5 and
   R4 not run (M down); every compare row's relative difference at most 2e-15 (R4's 8 ulp of the hi words in memory,
   plus a320w56's lo words, which the resample drops), and `compare Delta` 0.
6. Controls on a320w56 to M 384, each exit 1 and `RESAMPLE no`, with at least these gates failing: `--method numpy`
   (R2 or R3), `--mutate parity` (R3, R4), `delta` (R1), `chart` (R2), `theta` (R2, R3, R4, R5), `map` (R1, R5),
   `hardcut` (R2 only, by its premise: hp_mismatch above 1e-10 while truth_bad is 0 and the FFT and round-trip parts hold).
