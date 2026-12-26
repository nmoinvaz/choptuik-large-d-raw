# I1328-rtshoot-speed-mm5: times of rtshoot before and after three speedups, and of the series solver's float64 option

Machine: macmini-m5-pro (Apple M5 Pro, 18 cores, macOS 27.2.1, rustc 1.100.1), with tests and small benches of dh370-fedora in dh370/
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1328

The logs behind notes/CRATE_SURVEY.md, sections 4.3 and 4.4, of choptuik-large-d. All runs are of 2026-12-26, times are UTC and come from
the logs or the files. Other sessions' jobs ran beside every run; the load is in the logs. Each time is one run.

## rtshoot/: whole solves of solution 3 at D 3.01, M 192

Start: states/start.rts, the low-D walk's own predicted state (start_command.txt has the walk's command). Options are the walk's.

| log | program | threads | from | load at the start | wall | user time |
|---|---|---|---|---|---|---|
| old.log | bench copy with GS_OLD and TC_OLD set: the loops of main at 55cd4ef51 | 4 | 14:57:49 | 38.5 | 1439.8 s | 3097 s |
| new.log | bench copy: 53b200db8 and 4d9386b24 | 4 | 14:39:47 | 37.2 | 1081.2 s | 2632 s |
| product4.log | 272fb7196, with timers | 4 | 15:24:56 | 36.8 | 909.1 s | 2259 s |
| product8.log | the same binary | 8 | 15:40:05 | 33.3 | 623.9 s | 2424 s |

* q.sh, q4.sh: the runs; rtgs_q.log, rtgs_q4.log: their start times and loads. b.sh, rtgs_b.log, rtgs_b4.log: the builds.
* bench_against_4d9386b24.patch, product_against_272fb7196.patch: what the two timed programs add to those commits (timers, the old
  loops behind the two environment variables, fewer sizes).
* phases.py, phases.log: seconds a phase, from the program's own lines. shares.py, shares.log: the note's table.
* compare_rt.sh, compare_rt.log (15:52): the four final states against each other. old and new are the same bytes, and the same as the
  walk's own result; product4 and product8 are the same bytes; new and product4 differ by at most 2.9e-12. states/ has the three states.
  states.py: the comparison.
* gram_schmidt_test.sh, gram_schmidt_test.log: the first bit test of the new Gram-Schmidt against the old loop.
* From about 15:24:56 to 15:27, a check with 2 threads (series_f64/f64opt2.log) ran beside product4.

## dh370/: tests and benches

* bits.log: the Taylor coefficients point by point against the whole fields, ten number types, 0 numbers differ; a start off by 1e-15
  changes them in each type (test.sh runs it).
* branch.log: the same test as it is in the crate (9ea5c753e). prodbr.log: all 18 unit tests with 272fb7196.
* matmul.log: `cargo test --features few-sizes --locked` of 3c0b5bf85 (all three changes on merge/rt-fast), 35 tests pass, 15:43 to 16:07.
* prod.log, prod2.log: the loops against multidouble's dd_matmul alone, and the block sizes (prod_bench.rs, prod_bench.toml).

## series_f64/: ladder_newton_n with f64 = 0 and f64 = 1

* pair.sh, lad_pair2.log: three pairs, 14:01 to 14:33, 4 threads, tol 1e-6. s4_D is solution 4 from D 9.5 to D 9, s4_M from M 49 to 57 at
  D 8.5, s6_J is solution 6 from J 1250 to 1490 at D 13. *_f0.log and *_f1.log are the solver's own outputs.
* The starts are states of macbook-air-m3, padded with zeros by pad.py: out-1326s4low/states/s4_D9.5_M33_J1600, s4_D8.5_M49_J2800 and
  out-1326six/states/s6_D13_M57_J1250_a0.075. The states are not copied (5 to 14 MB each).
* compare_series.py, compare_series.log: the largest difference of the final states of each pair.
* f64opt2.log: check_ladder_f64.py of wip/i1326-f64-option at bc7ba6217 on s3_D16_M33_J170 (I1326-series-low-macm3/states), with both
  mutations (exit 0, 1, 1).
* f64opt.log: the same check at 1c2cde248. There --mutate=accept passes: the check compared only the states, and a float64 last step does
  not show in them. bc7ba6217 also tests which step came last.
