# clu_item3: hp's mode-count outputs with multidouble's libm-free `ln_f64` and `clu_logdet`, against libm

Machine: dh170 (x86-64 Linux, Fedora). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169 (item 3). Written
4 Dec 2026.

Question (t5): which of hp's stored mode-count outputs change when `ln_f64` (the real LU's `sign_ln_det`) and `clu_logdet`
(the complex LU's per-pivot `ln` and `atan2`) are formed from multidouble's own double-double routines, rounded once,
instead of the platform's libm; by how much; and whether any winding count changes.

## Builds

Both are hp at 90fa4f57 (the last commit whose pins agree: multidouble 6.4.0, multishoot 5.1.0; main's `modecount_cx`
did not build until the port of #1172): its `modecount_cx` module, built with `hp/modecount_build.sh`, and its Python
(`modecount_common.py`). Neither build has an `hpkernel` of its own: every run here imports the venv's, built 3 Dec 19:01
from the #1157 checkout at f3ef2182 (multishoot 5.3.2). Its `hp/src`, `hp/python`, `Cargo.toml` and `Cargo.lock` are
those of main at d9312649 (`git diff --stat f3ef2182 origin/main -- hp/src hp/python hp/Cargo.toml hp/Cargo.lock` is
empty), so it is main's hpkernel, not 90fa4f57's. It makes the plan and the Taylor segments the matrix is built on.

| build | multidouble | worktree |
|---|---|---|
| V0 | 6.4.0 from crates.io (libm `ln`, `atan2`) | `~/Source/choptuik-1169-v0` |
| V1 | 6.4.0 plus branch `item3/640-clu`, b96e7ba (the libm-free routines of `fix/clu-logdet-libm`, ported to 6.4.0) | `~/Source/choptuik-1169-v1` |

V1 is a comparison build, not the PRs' tree: 6.4.0 is what 90fa4f57 pins.

## Point-by-point comparison, V1 against V0

`sample_evals.py` evaluates `mode_pivots` of `modecount_cx` at a stored state and a set of lambda and saves, per point, the
four head floats (ln|det|, arg det, min and max |u_kk|) and every pivot's ln|u_kk| and arg u_kk. `compare.py` compares two
such files bit for bit (`summary_v0_v1.txt` is its output over all cases, from the `*_v0_v1.json` files).

| case | points | head floats equal | max change of ln\|det\| and of arg det | pivots differing in ln\|u_kk\| per point | in arg u_kk per point | pivots per point | max change of ln\|u_kk\|, arg u_kk | rows differing |
|---|---|---|---|---|---|---|---|---|
| D 8.25 M32 | 6 | 24 of 24 | 0, 0 | 0-5 | 0-1 | 1408 | 2.08e-16, 5.55e-17 | 0 |
| D 61.0264 M32 | 6 | 24 of 24 | 0, 0 | 0-3 | 0-1 | 768 | 4.44e-16, 2.78e-17 | 0 |
| D 30.0688 M64 (4 points) | 4 | 16 of 16 | 0, 0 | 0-2 | 0-2 | 1792 | 4.44e-16, 2.78e-17 | 0 |
| D 30.0688 M64 (8 points) | 8 | 32 of 32 | 0, 0 | 0-6 | 0-5 | 1792 | 4.44e-16, 5.55e-17 | 0 |
| control: V1 with `--mutate=dmat` (D 8.25 M32) | 6 | 10 of 24 | 2.84e-13, 2.73e-12 | 148-238 | 0-520 | 1408 | 5.75e-12, 3.35e-12 | 0 |

A pivot that differs differs by one ulp of its logarithm or phase. No head float (the quantities a winding count and a
sign test read) differs at any of the 24 points; the pivot rows (which pivot is chosen) are the same. The control is V1
with the complex kernel's `dmat[0, 1]` moved one ulp up: it changes the head floats at 6 of 6 points, so the comparison can
fail (`d8mut_v0_v1.txt`, exit 1).

The error bars: none. Every number is a count of bit differences or the largest difference over the points listed, not a
sample estimate and not an enclosure. The lambda of each case are in its `.log` files.

## Stored references

Two stored files, each from a macOS (Apple M3) checkout of an older commit with an older multidouble. Which commit made
each, and whether Linux reproduces it, is below; V0 and V1 are on hp 90fa4f57 and multidouble 6.4.0.

| file | made by | multidouble | V0 equals the stored | V1 equals the stored | the older module on Linux |
|---|---|---|---|---|---|
| I552-macm3 `kf22.json` (D 61.0264 M48 kf22, 45 items) | macm3 worktree of ecca9c53 (raw folder committed 2026-11-11) | 4.1.0 | 27 of 45 | 27 of 45 | 45 of 45 |
| I473-macm3 D 30.0688 M64 evals (8 points, 32 head floats) | macm3 checkout of bfe5fd54 (count started 2026-11-10 16:25 PST) | 4.0.0 | 31 of 32 | 31 of 32 | 7 of 8 (only the 2 points that were run) |

`pivots_kf22_compare_stored.txt` (`compare_kf22.py`): V0 and V1 each equal the stored kf22 in 27 of 45 items. The 18 that
differ are 14 floats and the four `top` lists. The floats are `plain.lndet` and `plain.pmin`, and `total`, `lndet` and
`pmin` of each of the four shifts. ln|det| (about 355 to 465) differs by up to 2.4e-6 absolute (7e-9 relative); `pmin`
by 7e-11 to 1.4e-7 relative; a `total` (a difference of two ln|det|) by 1.1e-6 to 1.25e-6 absolute, which is 1e-8 of the
two `hi` totals (about 106 to 109) and 66% and 98% of the two `lo` totals (about 2e-6, so the whole value). Every count,
verdict and threshold is equal (`moved`, `carry90`, `rows_differ`, `verdict`, `thr`). An earlier version of this file said
19 of 41: that counted 8 items the stored file does not have as differing. The October evals caches do not reproduce at
V0 either, so none of them is a bit reference for these builds, and this comparison cannot say which of V0 and V1 is
nearer to a stored value. The stored kf22 is the difference of near-equal quantities: its `lo` totals are at the size of
the rounding, so a change that leaves every count alone moves them by their own size.

The older module is that commit's `modecount_cx` (its hp crate and multidouble, built here with `hp/modecount_build.sh`,
5 to 6 min each: `build_old.sh`, run by `run_b552.sh` and `run_b473.sh`), on the venv's `hpkernel` (main's source, above),
which computes the state's plan and the Taylor segments, and on that commit's own Python driver. The plan is not stored
with the evals, so whether it is the plan the stored values were made on is not known. A rebuild of bfe5fd54's own `hpkernel` was stopped
after 31 min (rustc 23 GB, the machine at 30 of 31 GB), past the 30 min allowed.

- kf22 (`pivots_kf22_b552.json`, `compare_kf22.py`): ecca9c53's module gives all 45 stored items equal in bits. The
  difference between the stored kf22 and V0 is therefore a version difference (multidouble 4.1.0 and the hp crate of
  ecca9c53 against 6.4.0 and 90fa4f57), not a platform one.
- #473 (`d30m64_b473.json`, `sample_det.py`): bfe5fd54's module gives V0's value at lambda
  1.0877727272727267+4.79811235253509i (arg det 0x1.b634323558aa0p+0, the stored 0x1.b634323559aa0p+0, 2^-40 apart) and
  the stored value at 0.124 (4 of 4 floats). So the version of `modecount_cx` and multidouble does not explain the one
  differing float. What is left is the platform (libm) or the `hpkernel` side, which was not rebuilt; see the next section.
- #473, check 5's `pmin` (`run_pmin.sh`, `pmin_b473.{json,log}`, `pmin_v1.{json,log}`, `check_v0.log`): at lambda
  4.047931818181818+4.79811235253509i the stored min |u_kk| is 0x1.bd344c627b4f8p-15, and V0's `modecount_check.py --quick`
  exits 1 on it (check 5). bfe5fd54's module, V0 and V1 all give 0x1.bd344c627b4f7p-15 on Linux: one ulp below the stored
  value (relative 1.28e-16), with ln|det|, arg det and max |u_kk| equal to the stored. So a version does not explain this
  float either. V1 forms each pivot's modulus with `hypot_f64` (double-double, rounded once; error measured at 2.644 u², not
  proved) and V0 with libm `hypot`; both give the same bits here, so glibc's `hypot` agrees with `hypot_f64` at this pivot.
- The Mac run (`mac_run.sh`, below) forms both points with the old module and V1 on macOS, on a plan compared with
  dh170's (`plan_compare.py`; dh170's: `plan_d30m64_v0.json`, sha256 49ee78f3ef229818, 33 ends). t5 ran it on mm5 (macOS arm64;
  raw `I1169-mm5`, #1169 comment 7415411393): the plan is equal in all 33 ends and the matrix hashes equal dh170's; bfe5fd54's
  module reproduces the stored values at both points (4 of 4 floats each) and V1 gives dh170's Linux values. The stored
  macOS values differ from Linux's only through the per-pivot libm, which V1 removes.

## How often libm is not the correctly rounded value

`libm_probe.py 20000 1`: 20000 random pivots (parts built by `ldexp`, so no libm call makes them), the platform's `hypot`
(numpy), `log` and `atan2` against mpmath at 200 bits rounded once. `libm_linux.json` stores dh170's outputs, which another
platform compares with (`--against`); `libm_probe_linux.log` is the run, `libm_probe_linux_against.log` the same platform
against its own file.

| function | differs from the correctly rounded value, of 20000 | at most | controls (formulas that round twice) differ |
|---|---|---|---|
| `hypot` | 92 | 1 ulp | 3389 |
| `ln` | 3 | 1 ulp | 19999 |
| `atan2` | 25 | 1 ulp | 19993 |

glibc 2.44 on x86-64, numpy 2.5.4. The counts are of this seed and these inputs, not an estimate of a rate over pivots
(the pivots of a real elimination are not these inputs). The comparison is itself checked: the outputs against themselves
differ at 0 and with one moved by an ulp at 1, and the run exits 1 if not. V1 forms none of the three with libm.

## Why one ulp of the sum is cheap to move

`clu_logdet` forms arg det as an f64 sum of the pivots' phases (plus pi at each row interchange), reduced mod 2 pi at the
end. The raw sum is 2600 to 8000 at these cases, where one ulp is 4.5e-13 (2^-41) to 9.1e-13 (2^-40): the stored
difference at D 30.0688 M64 (-9.095e-13) is one ulp of the sum. `arg_sensitivity.py` replays the sum from the saved
phases (it reproduces the head arg bit for bit at all 20 points of three cases) and moves k random pivot phases one ulp
up or down, 2000 trials per point (`arg_sensitivity_<case>.txt`; with `--all`, `arg_sensitivity_all_<case>.txt`, which
also moves every pivot's phase, the case of a libm that moves all of them). The numbers are the fraction of trials in
which the reduced sum changes (the files print it as "in 0.0055 of 2000 trials"), averaged over the case's points:

| case | pivots | k = 1 | k = 6 | k = 50 | k = 250 | every pivot | range of the every-pivot fraction over points |
|---|---|---|---|---|---|---|---|
| D 30.0688 M64 (8 points) | 1792 | 0.0003 | 0.0011 | 0.011 | 0.047 | 0.199 | 0 to 0.88 |
| D 61.0264 M32 (6 points) | 768 | 0.0003 | 0.0013 | 0.012 | 0.061 | 0.184 | 0 to 0.55 |
| D 8.25 M32 (6 points) | 1408 | 0.0005 | 0.0013 | 0.010 | 0.054 | 0.179 | 0 to 0.50 |

So a change that moves every pivot's phase by an ulp moves arg det at about one point in five, by one ulp of the sum. The
stored D 30.0688 M64 arg differs from V0's at 1 of its 8 points, by one ulp of the sum (1 of 8 where 0.2 is expected: for
8 points at the same p = 0.2 at each, which the 0 to 0.88 range makes rough, the chance of 0 or 1 is 0.50). This is a
sampling argument: a perturbation of this size reaches the stored value at a frequency the data fit. It does not say which
perturbation (a libm, a plan end, a version of the Taylor driver) produced the stored bits. A random one-ulp model is
also not the libm model: libm's differences are not random signs on every pivot, and V0 against V1 differs at 0 to 6
pivots per point (the k = 6 row) and moved no head float at any of the 24 points of the table above (96 floats), as the
k = 6 mean of about 0.001 predicts.

## Winding counts

A winding count is the sum of the wrapped phase steps of arg det over the points of a scan. `winding_margin.py` reads every
stored record (`winding_margin.json`: 1113 records in 229 files): the largest step is 0.4954 rad, the least margin of a
step to the wrap at pi is 2.646 rad, and the largest distance of a stored winding from an integer is 3.8e-5 turn. V1 moves
the head floats by 0 at all 24 points above, and the largest head difference against a stored value is 9.1e-13 in arg det
(above). With the README's rounding bound 5e-10 as the change of arg det at every sample and 699 points at most, a sum
moves by at most 1.11e-7 turn, against a room of 0.49996 turn. No winding count changes. The sign of a real `det` is from
the signs of the pivots and the interchanges (`sign_ln_det`), not from `ln_f64`, so no sign test moves. This is arithmetic
on stored records and a bound taken as 5e-10, not a run of the counts on V1.

## The Mac run on dh170 from nothing, and the plan-end scan

`mac_run.sh` was run on dh170 as a clean room, in new `WORK` and `OUT` directories (`cleanroom_dh170/`): `setup` and `build` from
nothing (`setup_build.log`: V1 407 s, b473 383 s at load 9), `libm` alone (`libm_probe.log`: its outputs equal `libm_linux.json`), and
`run` alone (`run_stage.log`). `all` was not run as one command. The plan equals dh170's (`plan_compare.log`: 33 of 33 ends, sha256
`49ee78f3ef229818`). The two modules agree with each other and with the earlier runs:

| point | quantity | stored (macOS) | b473 | V1 | matrix sha256 (both) |
|---|---|---|---|---|---|
| 1.0877727272727267+4.79811235253509i | arg det | `0x1.b634323559aa0p+0` | `...58aa0p+0` | `...58aa0p+0` | `0ca658036af16309` |
| 4.047931818181818+4.79811235253509i | min \|u_kk\| | `0x1.bd344c627b4f8p-15` | `...4f7p-15` | `...4f7p-15` | `64d51c593b43d0e2` |

At each point three of the four head floats equal the stored ones (`det_b473.log`, `det_v1.log`).

`segscan_table.txt` (`run_segscan.sh`, exits in `segscan/exits.txt`): the arg point with the plan unmoved and with each of the 18
powf-derived ends moved one ulp up and down, 37 runs. None gives the stored `...59aa0`: 35 of the 36 moved runs give `...58aa0` and
one (node 4, end 4, up) gives `...57aa0`. One end at a time, one ulp: several ends together and larger moves are not covered.

## `modecount_check.py --quick` on both builds

V0 and V1 each run the check (`run_check_one.sh`, D 30.0688 M64 state, `--quick --regress_n=4`) in its own checkout: V0 `check_v0.log`
(exit 1), V1 `checkb_v1.log` (exit 1). Both fail the same single check: check 5 at lambda 4.0479+4.7981i, where three of four head
floats equal the cached ones (the `pmin` of #473's file differs in its last bit, finding 1). Their logs are equal line for line
apart from the elapsed times, and their records (`check_v0.jsonl`, `checkb_v1.jsonl`, 193 values each) differ only in 7 timings:
every ln|det|, arg det, zero and `pmin` of real LU and complex LU is the same bit for bit, so 6.4.0's libm and V1's libm-free routines
agree through check 2 (hp's real-LU `mode_det`), check 4's zero search and checks 5 and 6 on this machine.

Controls: `--mutate=dmat` (`mut_v0.log`, `mut_v1.log`) moves the complex kernel's `dmat` entry one ulp. Each exits 1 with 5 checks failed
(check 2, the matrices at 1.7 differ, and check 5 at all four points, against one failed point without the mutation), as the
mutation's own message requires, so the check can fail.

Finding 1 is closed: on macOS, bfe5fd54's module reproduces the stored values and V1 gives this machine's (`I1169-mm5`, #1169 comment
7415411393). That run is t5's; this folder holds the Linux side.

## Not covered

- hp's real-LU `Solver.mode_det` (`DDLu::logdet`, which calls `sign_ln_det` and `ln_f64`) is run by check 2 of
  `modecount_check.py` at lambda 1.7 and by check 4's search for the gauge zero (`det_real`); no stored output of the
  stored-reference comparisons above goes through it (the evals caches and `modecount_pivots.py`'s kf22 use
  `modecount_cx`'s complex path). Its only comparison is V0 against V1 in the check's own records, below.
- No build on macOS or Windows: libm differs there, which is the reason for the change. On this machine V0 against V1
  shows the two differ in the last bit of 0-6 of up to 1792 pivots per point; it does not say which is nearer the true
  value. `scripts/clu_one_pivot.py` of `fix/clu-logdet-libm` forms 1 x 1 pivots from mpmath for that.

## Files

Commands, from this folder (`HPDIR` is a built hp checkout, the venv `~/Source/choptuik-1157/.venv`):

    ./run_case.sh TAG STATE EVALS N [opts]   # sample_evals.py on V0 and V1, TAG_v0.npz and TAG_v1.npz
    python3 -I compare.py A.npz B.npz [--stored] [--json=OUT]    # exit 1 if any pivot differs in bits
    ./run_pivots.sh TAG               # I552's kf 22 command on both builds
    ./run_check.sh TAG [opts]         # modecount_check.py --quick on V0 then V1
    ./run_check_one.sh TAG V [opts]   # one build, refuses to overwrite its log
    python3 -I winding_margin.py RAW_DIR [--eps=E] [--json=OUT]   # the margins above
    python3 -I sample_det.py HPDIR STATE EVALS OUT.json --M=64 --points=RE,IM:RE,IM [--matrix]   # det M's four head
                                      # floats at chosen lambda against the stored evals; --matrix adds the sha256 of M;
                                      # exits 1 if a head float differs from the stored (`d30m64_*.json`, `pmin_*.json`)
    ./run_pmin.sh b473|v1             # the pmin point of check 5, one build
    python3 -I plan_probe.py HPDIR STATE OUT.json --M=64   # the plan (Taylor segment ends, hex) and its sha256
    python3 -I plan_compare.py A.json B.json   # PLAN EQUAL or the ends that differ in ulps; exit 1 if they differ
    ./run_segscan.sh, python3 -I segscan_table.py segscan   # each powf-derived plan end moved one ulp, det at the arg point
    python3 -I libm_probe.py [N] [SEED] [--out=F] [--against=F]   # libm against the correctly rounded value (above)
    PY=... HP=... RAW=... WORK=... OUT=... ./mac_run.sh setup|build|libm|run|all   # the run for another machine
                                      # (`item3_640_clu.patch`: b96e7ba as `git format-patch`, applies to multidouble 6.4.0)

`cleanroom_dh170/`: the Mac run's stages on dh170 from nothing; `segscan/` and `segscan_table.txt`: the plan-end scan.

Sequence of runs: `exits.txt`. `compare.py` first took a change of arg det as pi-shifted before wrapping, which rounds a
change below 4e-16 to zero; it reduces before shifting now, and every `*_v0_v1.json` was recomputed with it.
