# I1153-dh170/kernel_ab/fused2: F2 (441d6f30c, two loops in lane_cs_sd) against Y, F and X on x86

Machine dh170 (Intel i7-7700, AVX2), issue https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (t5's 01:36 UTC
order). Job 2 of #1274 ran beside everything here.

- F2 = 441d6f30c, on top of F = 783d46c8f (diff: hp/src/model.rs, 7 insertions, 2 deletions). Y = c898bc3ba, X =
  8259d1c46 (venv-1274; t5's note called 8259d1c46's build "Y"; both are timed). Worktree choptuik-kab-f2, venv-kab-f2,
  low-memory recipe (4 jobs, nice 10): `build_f2.log`, `build_f2.err` (exit 0, 1:11:07, peak 6.7 GB).
- `kab_f2.sh` is the whole driver (`driver.log`). Step 1, `test_f2.log`: the cols_ bit test passes, 0 entries differ on
  every line, every control fires (smallest 111). Step 2, `time_<n>_<B>.log`: Y F2 F F2 Y F X X, `step_timing_check.py
  --driver=installed --threads 4 --reps 6`. The script's own closure checks 1, 2 and 4 fail in every log, as on every
  build; the `exit 0` lines in `driver.log` are wrong, since `$?` there is read after a command substitution.
  `summarize.py` is ../summarize.py with a build name of a letter and an optional digit; `summary_fused2.txt` is its output.
  Step 3, `F2_top.txt` (perf record -F 999 on F2, cycles:u, --threads=4 --reps=3, flat) and `F2_annotate.txt`,
  `F2_annotate_mix.txt` (`annotate_mix.py`); F's are in ../perf/callgraph/.
