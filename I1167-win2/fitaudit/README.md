# I1167-win2/fitaudit: fit_audit.py over the 241 other scripts of main with a numpy fit call (t5's order of 4 Dec 2026, under #1167)

Machine: win2 (Windows 11, x86-64, 20 cores), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1167 (the table is a comment there).
Code under test: main 8b7923e1 (git archive, no change to any script). Runs from 11:00 to 11:45 UTC on 4 Dec 2026 (the pool's log lines are PST, UTC-8), at below-normal
priority, one BLAS thread each, beside D 100000. Each pool ran 1 to 5 jobs, and several pools overlapped, so more than the ordered five ran at times (up to about a
dozen around 11:15 UTC, for a few minutes).

## What was run

`tools/rank.py` lists the scripts of main (250) with a numpy lstsq, solve or polyfit text; the 9 that part 4 already audited (fit_audit, la, gamma_compare,
values_table, lowD_max, dd_fits, rational_fit, fit_gamma, fit_inf) are left out: 241. It orders them by the numbers on the lines of the notes, proof notes and
GAMMA.md that name the script (and the three lines after; a proxy, `rank.json`). `tools/cmds.py` and `tools/auto_jobs.py` take the command from the notes or the
script's usage block; `tools/mkjobs.py` holds the commands I wrote by hand (batches B1 to B17, `jobs/`). Each job is `fit_audit.py --log=... SCRIPT ARGS` in the
script's own folder of a git-archive work copy (`tools/fa_pool.py`: a cap per job in minutes, the tree killed at the cap).

Two venvs (`venvs.txt`): `venv-i1167fa` = venv-md670's packages (multidouble 6.7.0, the dd path of la.py) plus hpkernel 0.1.0 and sympy copied from venv-main1157;
`venv-i1167nb` = PyPI wheels (numba 0.68.1, numpy 2.5.5) plus multidouble 6.7.0, for hier_nb.py (SETUP.md lists numba).

## Two changes to the audit tool, in the work copy only (`tools/fit_audit_complex.diff`; main's fit_audit.py is unchanged)

1. Complex systems. main's `fit_audit.py` casts a complex matrix to float64 (a ComplexWarning), so a complex fit was audited on its real part: a cond-1 solve showed a
   float64 error of 0.34. The work copy embeds a complex system as the real one [[Re, -Im], [Im, Re]] and compares the complex solution; the calls are marked `solvec`,
   `lstsqc`. Not yet in main.
2. `FA_SWAP=1` (the job ids ending `__swap`): the wrappers hand the caller the double-double solution rounded to float64, so the script prints what its own float64
   fits would give if they were exact. `tools/swapdiff.py` and `report.py` compare the two stdouts number by number (numbers below 1e-10 and timing lines
   ignored): the first digit that changes is the direct measure of what the quoted digits are worth. A `__swap` run is the same command in the same state.

## Files

- `fitaudit_table.tsv`: one row per script (241), by the numbers its notes quote: status, the command, calls, worst cond, cond x 2^-53, worst measured float64 error,
  the swap result, quoted digits, verdict, basis, what moves or why it was not measured. `tools/final.py` builds it from `report.json` logic and `tools/manual.json`
  (my reading of the notes for the BAD and the main OK entries; the other OK rows are automatic: the swap run changes nothing at 8 digits, or cond x 2^-53 below 1e-10).
- `site_stats.tsv`: per job and call site, the calls and the median, p99 and max of cond and of the error (`tools/logstats.py`).
- `swapdiff.txt`: every swap run against its plain run. `summary_per_job.tsv`: the per-job reduction of the audit logs.
- `logs/`: `<job>.out` (the script's stdout), `<job>.fa.log` (one line per audited call; the 10 logs over 2 MB, up to 480 MB, are cut to `.head1000` and `.tail1000`;
  their content is in `site_stats.tsv`), `_exits.tsv` (id, exit, seconds, capped).
- `jobs/`, `pools/`, `tools/`: the job lists, the pool logs, the scripts, `rank.json`, `cmds.json`, `manual.json`, `uninstrumented.json` (39 quoted scripts that also use
  linear algebra the audit does not instrument: scipy.linalg, np.linalg.inv, pinv, qr, svd, eig, scipy.optimize).

## Caveats

- The verdict compares the swap run's printed numbers with the digits the notes quote; where no swap run exists, cond x 2^-53 and the measured error stand in. cond x 2^-53
  is a bound and is often far above the measured error (p2c_theta0: 5.4e21 against 2e-16).
- `final.py`'s quoted-digit column is manual for 14 scripts and otherwise "not determined".
- check_numbers.py --full ran twice (`check_numbers_full2` in a pristine copy, plain and swap): 2450 of 2450 pass both ways. `check_numbers_full` (exit 1, 10 failures)
  ran in a copy where an earlier swap run of css_fit.py had overwritten `solver/matter/data/css_fit_k1.json`: an artifact of my runs, not a finding.
- anm_resolve73_u's exit was entered by hand after the first pool died on a bad quote (`g_fits.py"""` in a note's command line); its output and log are complete.
