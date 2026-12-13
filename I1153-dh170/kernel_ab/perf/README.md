# I1153-dh170/kernel_ab/perf: flat perf profiles of Y (c898bc3ba) and W (37da22587) on the bisect's timing run

Machine dh170 (i7-7700, AVX2), perf 7.3.8, issue #1153 (t5's order of 23:06 UTC, 13 Dec 2026). Part of ../README.md.

Per build: `perf record -F 999 -o <B>.data -- <venv python> step_timing_check.py --driver=installed --threads=4 --reps=3`
run in that build's worktree hp/, then `perf report -i <B>.data --no-children --sort symbol --stdio`, `head -60` into
`<B>_top.txt`. Event cpu/cycles/Pu (user space only), Y 119K samples (3.709e11 cycles), W 142K (4.611e11 cycles).
Job 2 of #1274 (8 threads) ran beside both, so the sample totals include its contention. The .data files are not
pushed. `compare.txt` is `top_compare.py` over the full reports: top 15 of each, and the change in share and in samples.
The builds are the low-memory recipe (LTO off, 16 codegen units), not fat LTO; symbols are present at function level.
