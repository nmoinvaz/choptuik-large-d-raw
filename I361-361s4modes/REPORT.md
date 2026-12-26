# #361: growing modes of the fourth and fifth echoing solutions (t5c, surface-laptop-4)

## Verdict

Neither count meets the task's bar.

- **Fourth: 9 eigenvalues found** with Re λ ≥ -0.1, so 7 growing modes: 0, 1 (gauge), 2 and three pairs,
  2.139273 ± 1.126087i, 2.720351 ± 2.227643i, 3.290424 ± 3.345052i. Numerical evidence for at least these nine.
  Blocks (96, 31) and (100, 35) hold 0, 1, 2 within 1e-10 and agree on the pairs within 3e-12. A walk along Re λ = 1.2
  counts 7 on each (2 and the pairs); the same walk on the third's (60, 31) block gives 5.0000, its known number.
  No float64 winding can count the whole line: from about J = 76 the determinant is
  rounding left of Re λ ≈ 1. An eigenvalue with -0.1 ≤ Re λ < 1.2 could be missed.
- **Fifth: not counted.** Three pairs agree within 1e-10 on (108, 35) and (116, 31): 2.6928 ± 2.1924i,
  3.2531 ± 3.2854i, 3.8145 ± 4.3907i. Neither block holds 0, 1, 2 (conditions 5e15 to 3e16), and a walk along
  Re λ = 1.5 does not settle. It needs an inverse more precise than float64; you offered yours.
- Forecasts were 9 and 11 eigenvalues. The fourth agrees as far as it goes.
- The limit was the block's powers, not its harmonics, and not the center's cut.
- On your note about the coefficients: here they are formed in 192-bit fixed point, no FFT, and the fourth's values do
  not move between the two blocks. Cutting the center at J 115 or 100 and correcting it again moves them by less than
  5e-16. The float64 part that fails is the determinant of the walk and the preconditioner.

Raw output: choptuik-large-d-raw, folder `I361-361s4modes`, commit 797e0a736.

## Commits (branch wip/i361-modes-s4s5, from 46bf9feb4)

    6770d276d mode_hlu: factor the block by its structure in the power (#361)
    92265cde3 center_ladder: mix the steps and keep a restart file (#361)
    ec98d7076 mode_dd: walk first, then refine to its count in block mode (#361)
    42219bc0b mode_dd: count the exponents modulo their period (#361)
    0f6fcd4b3 mode_dd: hold one structured copy at a time in block mode (#361)
    9a3bb8138 modes_all_csv: count values 2 i omega apart once (#361)
    7f19078a6 mode_dd: walk right of any line, or refine without a walk (#361)
    94a1faecf mode_dd: skip the zero blocks in the residual (#361)
    608bcab95 mode_dd: start a list without a walk from Arnoldi values too (#361)
    2b129c7bf center_ladder: offset the starting omega for the jac control (#361)
    5a99c051f mode_dd: list a value once when two starts reach it (#361)
    747d0e552 inner_conv: add the block probe and the determinant rounding test (#361)
    c0ff8ab9e A_all_modes_second: give the counts of the fourth and fifth solutions
    d34b3b109 A_all_modes_second: add the table rows and figure for solutions 4 and 5
    656c2b8f8 mode_dd: make the output folder before the first partial write (#361)
    8d5ede297 A_all_modes_second: show the fourth's values do not move with the center's cut
    5ae1181ab A_all_modes_second: add the walk's control on the third solution

origin/main has moved since. A trial merge conflicts in SOFTWARE.md only, which `make_doc_index.py write` regenerates.

## Commands, exit codes, decisive lines

Run from `out-361s4modes/` with the scripts of the worktree's `solver/inner_conv/`. `runs.tsv` has every run.

| run | exit | decisive line |
|---|---|---|
| `s3_dd_J60_M31` | 0 | winding 7.0000 from 309 points in 911 s: 7 eigenvalues with Re >= -0.1 |
| `s3_dd_J60_M31_block` | 0 | winding 7.0000 from 309 points in 599 s: 7 eigenvalues with Re >= -0.1 |
| `ctl_s3_counted_final` | 0 | winding 7.0000 from 309 points: 7 eigenvalues with Re >= -0.1 |
| `ctl_s3_walk_line` | 0 | winding 5.0000 from 303 points: 5 eigenvalues of the block with Re >= 1.2 |
| `dense_s1_J40_M21` | 0 | winding 3.0000 from 203 points in 49 s: 3 eigenvalues with Re >= -0.1 |
| `dense_s1_J40_M21_lost` | 1 | winding 3.0000 from 203 points in 46 s: 3 eigenvalues with Re >= -0.1 |
| `probe_s4_J60_M31` | 0 | mode 2: residual of the exact vector in the block 3.30e+00; block eigenvalue +2.062872170070+1.441889e-20i, error 6.287e-02, overlap 0.999720, step 1. |
| `probe_s4_J60_M45` | 0 | mode 2: residual of the exact vector in the block 5.44e+00; block eigenvalue +2.185865010558-1.685208e-21i, error 1.859e-01, overlap 0.996287, step 1. |
| `probe_s4_J76_M31` | 0 | mode 2: residual of the exact vector in the block 3.08e+00; block eigenvalue +2.000013213789-3.624270e-20i, error 1.321e-05, overlap 0.999735, step 3. |
| `center_l4c` | 0 | PASS largest \|F\| 1.390e-22 (tol 1e-20); total 137 s |
| `center_l5f` | 0 | PASS largest \|F\| 4.623e-17 (tol 1e-16); total 901 s |
| `center_off2_none` | 0 | PASS largest \|F\| 4.976e-09 (tol 1e-08); total 106 s |
| `center_off2_jac` | 1 | FAIL largest \|F\| 3.575e-08 (tol 1e-08) (mutation jac); total 113 s |
| `center_mut_sign` | 1 | FAIL largest \|F\| 3.427e+08 (tol 2e-08) (mutation sign); total 35 s |
| `center_mut_omega` | 1 | FAIL largest \|F\| 8.414e-06 (tol 2e-08) (mutation omega); total 179 s |
| `center_mut_jac` | 0 | PASS largest \|F\| 4.991e-09 (tol 2e-08) (mutation jac); total 111 s |
| `center_l4_J115` | 0 | PASS largest \|F\| 4.915e-21 (tol 1e-20); total 261 s |
| `center_l4_J100` | 1 | FAIL largest \|F\| 1.606e-19 (tol 1e-20); total 273 s |
| `det_noise_J96` | 0 | tj 0.85: +2.00+5.00i: 1.7e-03  +0.57+4.93i: 7.7e-01  -0.10+2.00i: 5.8e+00 |
| `det_noise_J60` | 0 | tj 0.85: +2.00+5.00i: 1.8e-03  +0.57+4.93i: 6.0e-03  -0.10+2.00i: 7.8e-03 |
| `det_noise_s5_J116` | 0 | tj 0.85: +2.00+5.00i: 3.5e-01  +1.50+1.00i: 5.7e-01  +0.57+4.93i: 2.5e+00  -0.10+2.00i: 3.3e+00 |
| `s4_dd_J96_M31e` | 0 | errors of the modes 0, 1, 2: 9.56e-11, 3.48e-11, 7.12e-13; no walk: 9 distinct converged eigenvalues with Re >= -0.1 |
| `s4_dd_J100_M35` | 0 | errors of the modes 0, 1, 2: 4.92e-13, 1.57e-13, 2.97e-14; no walk: 10 distinct converged eigenvalues with Re >= -0.1 |
| `s4_walk_J96_M31` | 1 | winding 7.0176 from 461 points: 7 eigenvalues of the block with Re >= 1.2 |
| `s4_walk_J100_M35` | 0 | winding 6.9964 from 463 points: 7 eigenvalues of the block with Re >= 1.2 |
| `s4_dd_cut115_J96_M31` | 0 | errors of the modes 0, 1, 2: 9.56e-11, 3.48e-11, 7.12e-13; no walk: 9 distinct converged eigenvalues with Re >= -0.1 |
| `s4_dd_cut100_J96_M31` | 0 | errors of the modes 0, 1, 2: 9.56e-11, 3.48e-11, 7.12e-13; no walk: 9 distinct converged eigenvalues with Re >= -0.1 |
| `s5_dd_J108_M35b` | 1 | errors of the modes 0, 1, 2: 2.46e-01, 2.51e-01, 7.79e-01; no walk: 6 distinct converged eigenvalues with Re >= -0.1 |
| `s5_dd_J116_M31` | 1 | errors of the modes 0, 1, 2: 2.78e-01, 2.18e-01, 8.34e-01; no walk: 6 distinct converged eigenvalues with Re >= -0.1 |
| `s5_walk_J116_M31` | 1 | winding: the argument does not settle near (2.585105837417423+5.115715847666653j) |

The commands:

    s3_dd_J60_M31: mode_second.py center/s3.json spectrum --prec=dd --J=60 --M=31 --tj=0.7 --tj_count=0.85 --claim=7 --compare --from=float64/s3_J60_M31/spectrum_J60_M31.json --out=res/s3_J60_M31
    s3_dd_J60_M31_block: mode_second.py center/s3.json spectrum --prec=dd --lu=block --J=60 --M=31 --tj=0.7 --tj_count=0.85 --claim=7 --from=float64/s3_J60_M31/spectrum_J60_M31.json --out=res/s3_block
    ctl_s3_counted_final: mode_second.py center/s3.json spectrum --prec=dd --lu=block --J=60 --M=31 --tj=0.7 --tj_count=0.85 --claim=7 --starts=res/s3_J60_M31/spectrum_J60_M31_dd.json --out=res/ctl_s3_counted
    ctl_s3_walk_line: mode_second.py center/s3.json spectrum --prec=dd --lu=block --walk_only --line=1.2 --J=60 --M=31 --tj=0.7 --tj_count=0.85 --claim=5 --out=res/ctl_s3_walk
    dense_s1_J40_M21: mode_second.py center/s1.json spectrum --prec=dd --J=40 --M=21 --tj=0.7 --tj_count=0.85 --claim=3 --from=stored/I361-modes345-surface/res/s1_J40_M21/spectrum_J40_M21.json --out=res/s1_dense
    dense_s1_J40_M21_lost: mode_second.py center/s1.json spectrum --prec=dd --J=40 --M=21 --tj=0.7 --tj_count=0.85 --claim=3 --from=stored/I361-modes345-surface/res/s1_J40_M21/spectrum_J40_M21.json --mutate=lost --out=res/s1_dense_lost
    probe_s4_J60_M31: ../../../out-361s4modes/probe.py center/s4.json 60 31 0.7 0,1,2 --out=res/probe/s4_J60_M31.json
    probe_s4_J60_M45: ../../../out-361s4modes/probe.py center/s4.json 60 45 0.7 0,1,2 --out=res/probe/s4_J60_M45.json
    probe_s4_J76_M31: ../../../out-361s4modes/probe.py center/s4.json 76 31 0.7 0,1,2 --out=res/probe/s4_J76_M31.json
    center_l4c: center_ladder.py center/l4_part12.json.part center/l4.json --rho=1/60
    center_l5f: center_ladder.py states/n5_M81_J130.txt center/l5.json --rho=1/70 --keep=81 --tol=1e-16 --its=5
    center_off2_none: center_ladder.py states/n3_M49_J130.txt center/mut/off2_none.json --rho=1/45 --J=90 --Mc=61 --Jb=60 --Mb=25 --tol=1e-8 --its=2 --off=1e-6
    center_off2_jac: center_ladder.py states/n3_M49_J130.txt center/mut/off2_jac.json --rho=1/45 --J=90 --Mc=61 --Jb=60 --Mb=25 --tol=1e-8 --its=2 --off=1e-6 --mutate=jac
    center_mut_sign: center_ladder.py states/n3_M49_J130.txt center/mut/sign.json --rho=1/45 --J=90 --Mc=61 --Jb=60 --Mb=25 --tol=2e-8 --its=4 --mutate=sign
    center_mut_omega: center_ladder.py states/n3_M49_J130.txt center/mut/omega.json --rho=1/45 --J=90 --Mc=61 --Jb=60 --Mb=25 --tol=2e-8 --its=4 --mutate=omega
    center_mut_jac: center_ladder.py states/n3_M49_J130.txt center/mut/jac.json --rho=1/45 --J=90 --Mc=61 --Jb=60 --Mb=25 --tol=2e-8 --its=4 --mutate=jac
    center_l4_J115: center_ladder.py center/l4.json center/l4_J115.json --rho=1/60 --J=115 --its=3
    center_l4_J100: center_ladder.py center/l4.json center/l4_J100.json --rho=1/60 --J=100 --its=3
    det_noise_J96: det_noise.py center/l4.json 96 31 --z=2+5j,0.57+4.935j,-0.1+2j --tj=0.85
    det_noise_J60: det_noise.py center/l4.json 60 31 --z=2+5j,0.57+4.935j,-0.1+2j --tj=0.85
    det_noise_s5_J116: det_noise.py center/l5.json 116 31 --z=2+5j,1.5+1j,0.57+4.935j,-0.1+2j --tj=0.85
    s4_dd_J96_M31e: mode_second.py center/l4.json spectrum --prec=dd --lu=block --J=96 --M=31 --tj=0.7 --no_walk --starts=starts/s4_J60_M31_dd.json --inner=2 --max_lu=8 --step_tol=1e-18 --out=res/s4_J96_M31
    s4_dd_J100_M35: mode_second.py center/l4.json spectrum --prec=dd --lu=block --J=100 --M=35 --tj=0.7 --no_walk --also=2.139273+1.126087j,2.720351+2.227643j,3.290424+3.345052j,0.499+1.608j --shifts=0.55+0.8j,0.55+2.4j,0.55+4j --inner=2 --max_lu=8 --step_tol=1e-18 --out=res/s4_J100_M35
    s4_walk_J96_M31: mode_second.py center/l4.json spectrum --prec=dd --lu=block --walk_only --line=1.2 --J=96 --M=31 --tj=0.7 --tj_count=0.85 --out=res/s4_J96_M31
    s4_walk_J100_M35: mode_second.py center/l4.json spectrum --prec=dd --lu=block --walk_only --line=1.2 --J=100 --M=35 --tj=0.7 --tj_count=0.85 --out=res/s4_J100_M35
    s4_dd_cut115_J96_M31: mode_second.py center/l4_J115.json spectrum --prec=dd --lu=block --J=96 --M=31 --tj=0.7 --no_walk --also=2.139273+1.126087j,2.720351+2.227643j,3.290424+3.345052j --inner=2 --max_lu=8 --step_tol=1e-18 --out=res/cut_J115_J96_M31
    s4_dd_cut100_J96_M31: mode_second.py center/l4_J100.json spectrum --prec=dd --lu=block --J=96 --M=31 --tj=0.7 --no_walk --also=2.139273+1.126087j,2.720351+2.227643j,3.290424+3.345052j --inner=2 --max_lu=8 --step_tol=1e-18 --out=res/cut_J100_J96_M31
    s5_dd_J108_M35b: mode_second.py center/l5.json spectrum --prec=dd --lu=block --J=108 --M=35 --tj=0.7 --no_walk --also=2.692783+2.19235j,3.253125+3.285374j,3.814531+4.39066j --inner=2 --max_lu=8 --step_tol=1e-18 --out=res/s5_J108_M35
    s5_dd_J116_M31: mode_second.py center/l5.json spectrum --prec=dd --lu=block --J=116 --M=31 --tj=0.7 --no_walk --also=2.12+1.11j,2.69+2.19j,3.25+3.29j,3.8+4.4j --shifts=0.55+0.8j --inner=2 --max_lu=8 --step_tol=1e-18 --out=res/s5_J116_M31
    s5_walk_J116_M31: mode_second.py center/l5.json spectrum --prec=dd --lu=block --walk_only --line=1.5 --J=116 --M=31 --tj=0.7 --tj_count=0.85 --out=res/s5_J116_M31

Small controls (`logs/controls.log`):

| command | exit | last line |
|---|---|---|
| `mode_hlu.py check` | 0 | PASS: largest difference over its limit 3.2e-02 |
| `mode_hlu.py check --mutate=fill` | 1 | FAIL: largest difference over its limit 4.5e+12 (mutation fill) |
| `mode_hlu.py check --mutate=pivot` | 1 | FAIL: largest difference over its limit 3.7e+11 (mutation pivot) |
| `mode_dd.py walk --lu=block` | 0 | PASS |
| `mode_dd.py walk --lu=block --mutate=coarse` | 1 | FAIL |
| `mode_dd.py walk` | 0 | PASS |
| `mode_dd.py walk --mutate=coarse` | 1 | FAIL |
| `mode_dd.py banded` | 0 | PASS: largest difference from the full product 0.0e+00 |
| `mode_dd.py banded --mutate=short` | 1 | FAIL: largest difference from the full product 9.0e+00 |

Table (`logs/table_checks.log`):

| command | exit | last line |
|---|---|---|
| `modes_all_csv.py --mutate=walk` | 1 | FAIL (mutation walk) |
| `modes_all_csv.py --mutate=count` | 1 | FAIL (mutation count) |
| `modes_all_csv.py --mutate=mode` | 1 | FAIL (mutation mode) |
| `modes_all_csv.py --mutate=stable` | 1 | FAIL (mutation stable) |
| `modes_all_csv.py --mutate=ddcount` | 1 | FAIL (mutation ddcount) |
| `modes_all_csv.py --mutate=ddmode` | 1 | FAIL (mutation ddmode) |
| `modes_all_csv.py --mutate=ddstable` | 1 | FAIL (mutation ddstable) |
| `modes_all_csv.py --check` | 0 | PASS |

Repository checks, all exit 0: `wrap_prose.py --since origin/main`, `proof_status_lint.py`, `check_links.py`,
`make_doc_index.py check`, `check_csv_makers.py`, `solver/proof/check_la_sites.py`.
`check_numbers.py --selftest` exits 1 on one check of `data/cut_compare.json`, which this branch does not touch; its
34 input mutations are all rejected.

Notes on lines above:

- `center_mut_jac` passed: that mutation did not fire from a start this close. From a start with ω offset by 1e-6 it
  does (`center_off2_jac`, exit 1, against `center_off2_none`, exit 0).
- Runs named `_lost`, `_sign`, `_omega` and `_jac` are mutations: exit 1 is wanted.
- `s4_walk_J96_M31` exits 1 because 7.0176 is 0.018 from an integer and the runs' own limit is 0.01.
- `s4_dd_J100_M35` prints 10: that code listed mode 1 twice (fixed in 5a99c051f). The table script counts 9.
- `center_l4_J100` exits 1: 1.6e-19 after three steps, above the 1e-20 I asked for. The center was used as it is.

## Not done

- No winding over the whole line for 4 or 5, so no resolved count.
- The fifth holds no modes on any block run.
- The fourth's center command was not run end to end from the state: `l4.json` comes from a chain of the same program's
  restart files. The note's command starts from the kept step `l4_part12.json.part`.
- The state was not cut at J 100 and 115; the finished center was, then corrected again.
- The new block, walk and no-walk code has no independent review.

## Wrong or incomplete in the notes

- proof/A_all_modes_second.md said the fourth's (60, 31) block gives 16 eigenvalues right of the line. That block does
  not hold the operator's spectrum. The section is rewritten.
- On main, `mode_second.py`'s float64 path still needs its `--out` folder to exist. I fixed only the double-double one.

## Proposed findings row (status: numerical evidence)

The fourth echoing solution at D = ∞ has nine eigenvalues with Re λ ≥ −0.1 on blocks (96,31) and (100,35): 0, 1, 2 and
pairs 2.14±1.13i, 2.72±2.23i, 3.29±3.35i, so seven growing modes. A walk counts them right of 1.2; left of it no float64
winding works, so the count is not certain.

## Proposed issue comment

The fourth echoing solution at D = ∞ shows nine eigenvalues with Re λ ≥ −0.1 (0, 1 and seven growing) on two
double-double blocks, with a walk count right of Re λ = 1.2. It is not a resolved count: no float64 winding covers
−0.1 to 1.2. The fifth is not counted: three pairs agree on two blocks, but neither holds the exact modes 0, 1, 2.
Both need an inverse more precise than float64.
