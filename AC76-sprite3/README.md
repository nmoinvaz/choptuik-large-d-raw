# AC76-sprite3: unstable modes of cubic NLW's self-similar blowup at d = 5-12, 20, 50 and lambda*(d) to d = 400

Machine: Fly sprite (Linux x86-64, Python 3.14, mpmath, numpy), 2026-12-11 06:04 to 07:30 UTC, code at main 20152ec2 plus
`solver/harmony/nlw/` (now in main). The results are summarized in notes/HARMONY.md, section "Cubic NLW".

- `raw/sweep_d5_12.jsonl`: winding counts per (d, l), two contours (`nlw_checks.py sweep --dlist 5,6,8,9,10,11,12 --lmax 5 --procs 3`).
- `raw/largeD_roots.jsonl`: lambda*(d) at d = 20 to 400 at two resolutions (`nlw_largeD.py roots`); `raw/counts_d20.log`, `raw/counts_d50.log`.
- `final/`: every acceptance and control command with its exit code (`run_final.sh`, `run_final2.sh`).
- `check_d7*.log`, `selftest_mut.log`, `mutation_counts.log`: the d = 7 check and the mutations; `scratch/`: exploration scripts.

Not pushed: the task text, the agent's report and notes, and the paper's PDF and its text (third-party).
