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

## Results (2026-12-19 01:11–01:14 UTC; `runs.log`, `summary.out`)

The first pass (01:07–01:10 UTC at 719b0c67, `runs_try1.log`) printed the same gates, exits and output sha256, but its
compare rows named node 1's p and node 0's c `p1` and `c0`, as the centre's blocks are named. b88ceb0e names the node
blocks `p[i]`, `m[i]`, `a[i]`, `c[i]` and changes nothing else; every run was repeated there, and the three resampled
states are byte for byte those of the first pass.

Every run printed what was written above it, but for one predicted size: the h′ measure read 1.8e-14 to 2.6e-14, below
the predicted order of 1e-13 and far below its bar.

| run | exit | gates | key numbers |
|---|---|---|---|
| selftest | 0 | all 6 cases pass | |
| selftest, 7 controls | 1 each | every applicable case fails | |
| rs384w56 (320 → 384) | 0 | R1–R5 pass | h′ measure 2.39e-14 / 2.63e-14 (bar 1e-10); R3 4608 entries, 0 bad; R4 1.0 ulp; R5 0.98 u_b |
| rs320w56 (256 → 320) | 0 | R1–R5 pass | h′ measure 1.77e-14 / 1.90e-14; R4 1.0 ulp; R5 0.98 u_b |
| rs384to320w56 (384 → 320) | 0 | R1–R3 pass | against a320w56: every block within 3.3e-16 of its largest, Δ equal |
| ctl numpy | 1 | R2, R3, R4, R5 | |
| ctl parity | 1 | R3, R4, R5 | |
| ctl delta | 1 | R1 | |
| ctl chart | 1 | R2, R5 | |
| ctl theta | 1 | R2, R3, R4, R5 | |
| ctl map | 1 | R1, R5 | R5 2.5e5 u_b; the h′ measure on the new grid 2.2e-12, still under its bar |
| ctl hardcut | 1 | R2 only | h′ measure 3.3e-5 / 3.5e-5; R2's other parts hold (0 bad, FFT, round trip 1.0 ulp) |

The uniform path is unchanged: dh610's U320 resampled to 384 here at b88ceb0e (`uniform_u384.out`, output in a scratch
folder) gives `I1302-dh610/diag_c/U384s_D3.009156_M384.npz` byte for byte, sha256 56448a779f7aeb7e…, made on Linux by
25414a4a. Only the numpy FFT's band_tail differs (1.05e-16 here, 1.20e-16 there), as numpy's rounding does.

The uniform grid's premise would have judged these charts the wrong way round: the correct chart has 3.9e-9 of its
largest harmonic above s-harmonic 80 (`band_tail_info`, against that premise's 1e-12), and the hard-cut one 7.9e-17.

Information (`rs320w56_D3.009156_M320.json` compare rows, `summary.out`): a256w56 resampled to 320 against a320w56.

| field | blocks | largest \|d\| / max\|F\| | block |
|---|---|---|---|
| p1 (centre) | 1 | 1.217e-3 | p1 |
| c0 (centre) | 1 | 2.062e-7 | c0 |
| p (nodes) | 22 | 7.228e-4 | p[0] |
| m (nodes) | 22 | 7.072e-4 | m[0] |
| a (nodes) | 22 | 2.258e-5 | a[4] |
| c (nodes) | 22 | 3.080e-7 | c[7] |
| m_h (horizon) | 1 | 2.712e-4 | m_h |
| a_h (horizon) | 1 | 2.738e-7 | a_h |
| h | | 8.7e-16 | |
| h′ | | 3.5e-14 | |
| Δ | | +1.761850e-9 (absolute) | |

The fields differ far more than Δ does, and the difference is no shift in τ: one δ fitted to every block is 2.5e-9 and
removes none of it (`tau_shift.py`, `tau_shift.out`). It sits at the pulse, at index 193–199 of 320 where s0 is at 197.6,
in s-harmonics near 193 (full circle), and in p1, p[0] and m[0] its coefficients below harmonic 50 are 3.7e-8 to 3.8e-8
of the block's largest (`diff_spectrum.py`, `diff_spectrum.out`). The M′ 320 solve's own coefficients in harmonics
200–256 are 2.6e-4 to 5.0e-4 of the largest in those three blocks, and 1.0e-5 to 2.5e-5 above 256. So at the pulse the
centre's and node 0's odd fields change at the 1e-3 level from M′ 256 to 320, while Δ changes by 1.8e-9.

## The solve a runner would make from rs384w56 (not run here)

From `hp/` of a worktree of main (pilot.py is unchanged on `wip/i1302-resample`), with stage 3's kernel and stage 2's
flags. The start lacks map_planned, so pilot.py plans every segment on it after the gate, as for map_start.py's starts:

    IN=$R/I1302-mac-rs/rs384w56_D3.009156_M384.npz    # sha256 1af1ffce6168de25be45ed39cafe42d9a099af3d8b82077abf6f13f672d765c4
    FLAGS="--tol 1e-26 --it_max 8 --chord_from 1e-5 --chord_max 30 --gate_calls 3 --gate_F 1e-3"
    nice -n 10 $PY i1153/pilot.py $IN $O/smoke --threads 4 --it_max 0 --tag smoke_r384 > $O/smoke/r384.out 2>&1
    nice -n 10 timeout 14h $PY i1153/pilot.py $IN $O --threads 6 $FLAGS --tag r384w56 > $O/r384w56.out 2>&1
