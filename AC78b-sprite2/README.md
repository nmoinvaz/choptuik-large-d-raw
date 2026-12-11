# AC78b-sprite2: relativistic Hunter A and B, p = k rho, step 2: mode determinant, contour counts, Evans-Coleman branch to k = 0.9

Machine: Fly sprite 2 (x86-64 Linux), run 2026-12-11 16:11 to 17:48 UTC. Second step of the work in AC78-sprite2/.
Code: `solver/matter/fluid_css_det.py`, `fluid_css_count.py`, `fluid_css_counts_run.py`, `fluid_css_det_check.py`,
`fluid_css_det_constraint_check.py`, `fluid_css_det_controls.sh`, `fluid_css_ec_*.py`, `fluid_css_scan_k.py`,
`fluid_css_spurious.py` in main. Results: notes/HARMONY.md, section "Relativistic Hunter A and B, p = kρ".

```
counts.csv  ec_branch.csv  spurious.csv     contour counts, the Evans-Coleman branch, the spurious collocation eigenvalues
controls/        controls.log and the output of every control (K1 to K10), centre_exponents.txt
controls_handassembled/  an earlier, partly hand-assembled controls log (not quoted)
controls_prev/   first controls run (K8 reference bug, K9 threshold): not quoted
counts/          parts/ and logs/ of the 14 count jobs (exit_codes.txt), aborted_run1/ a first batch with a bracketing bug (not quoted)
ec/              continuation records pilot075, branch_B..G .jsonl (+ logs), sol/ and sol_post/ solution JSONs, scans (scan_k*,
                 window_k*, post_k0.891), ec_continuation.csv (sonic eigenvalues along the branch), ec_sonic_poles*.csv,
                 ec_branch_w*.csv, ec_branch_post_w*.csv, ec888_counts_R*.csv
hB_extra/        Hunter B above k = 0.1: pilot logs (no solution) and sonic-eigenvalue scans at k = 0.1, 0.11, 0.12
work/            scratch probes and the run scripts (run_counts.sh, run_spurious.sh); the EC scripts as they were run
```

The controls rerun on arm64 macOS from main's code: `FCS_RAW=<raw clone> ./fluid_css_det_controls.sh OUT` from
solver/matter, 16 of 16 with their expected exit (10 pass, 6 must fail).
