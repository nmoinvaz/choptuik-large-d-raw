# I1153-dh170/kernel_ab/fused: the fused Cauchy-sum build F (783d46c8f) against Y and Z on x86

Machine dh170 (Intel i7-7700, AVX2), issue https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (t5's 23:34 UTC order).
Job 2 of #1274 (`i1274job2`, 8 threads) ran beside every step here.

- F = 783d46c8f (branch perf/fused-cauchy-sums), worktree choptuik-kab-f, venv-kab-f, low-memory recipe (LTO off, 16 codegen
  units, 4 cargo jobs, nice 10): `build_f.log`, `build_f.err` (exit 0, 1:08:20, peak 7.5 GB).
- Z = b9064340b. `git diff --stat b9064340b 783d46c8f -- hp/src`: hp/src/cols_tests.rs 9 lines, hp/src/model.rs 39 lines;
  2 files, 39 insertions, 9 deletions. Y = c898bc3ba.
- Step 1, AVX2 bit check (`kab_test_f.sh`, `test_f.log`, `test_f.err`): `cargo test --locked --profile release-dev --lib
  cols_ -- --nocapture` with RUSTFLAGS="-C target-cpu=native", exit 0: both tests ok, no line with a nonzero "entries
  differ", every control fires.
- Step 3, timings (`kab_time5.sh`, `driver_time.log`, `time_<n>_<B>.log`): Y F Z Y F Z, `step_timing_check.py
  --driver=installed --threads 4 --reps 6`. The script's own closure checks fail on every build (exit 1, as in the earlier
  sets). `summary_fused.txt` is `../summarize.py --ratios=F/Z,F/Y,Z/Y` over the six logs. Ratios compare within this set only.
- Step 4, `F_t4.stat`: perf stat of F at --threads=4 --reps=3 as for Y and W (`Y_t4.stat`, `W_t4.stat` are copies from
  `../perf/`, run 23:10 UTC the day before; six events multiplexed, 67-83% coverage each).
