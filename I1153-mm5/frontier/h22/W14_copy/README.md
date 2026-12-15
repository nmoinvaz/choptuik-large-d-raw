# W14_copy: the interrupted copy-start run of W14 (n 15, D 3.01046875), lane A

Machine mm5, issue https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (and #1274).

What this is: W14 started at 03:07:46 UTC from the converged W12 as a copy start (Delta0 2.0720205836591761, 6 P13 - 8 P12 + 3 P11), pilot main 6e2e7554 (worktree choptuik-1153p). State 0 max|F| 4.14e-02, Newton call 1 began 03:08:14. Stopped at 03:10:59 UTC (SIGTERM to lane_a2.sh, pjo_c.sh and the pilot; the log has no end line) on t5 order of about 03:10: lane A builds every start with --keep_chart from now on. Nothing here is a converged result. The files: the pilot log run_W14_copy.out and the run records .log and .jsonl. W14 is rebuilt in ../W14.
