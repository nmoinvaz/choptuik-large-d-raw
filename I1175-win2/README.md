# I1175-win2: the float64 audit of every quoted number (issue 1175), win2's share

Machine: win2 (Windows 11, x86-64), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1175 (t5's order of 4 Dec 2026, Nathan's word "we could start the audit first"). Code: branch `wip/i1175-audit` of
choptuik-large-d (worktree `D:\choptuik-i1175` from main ad23a3a8), venv `venv-i1169` (multidouble 6.8.0, mpmath, numpy 2.5.4, scipy 1.18.1). Stop rule for steps 1 and 2: 4 h from 19:48 UTC.

## inventory/ (step 1, 4 Dec 2026)

For each of the 107 checks of `check_numbers.py` (2423 items): the stored files it reads, the producing script(s), the command, the inputs, the kind and how the producer was found.

- `inventory.csv`, `inventory.json`: one row per check. Columns: `kind` (S: reads a stored file that a script wrote; C: the check recomputes in process by importing repository code; A: arithmetic on constants or
  published numbers, no producer by nature), `producers`, `imports` (repository modules the check imports, one level through its helpers), `command` (the script's usage line, or the documented command, or what the check
  calls), `inputs`, `found_by`, `confidence` (strong: the check's docstring, the producer's docstring or a documented command name it; weak: inferred from the commit that added the file), `census` (static regex counts of
  float64 routine families in the producers and in the repository modules they import, to a closure), `reads`.
- `inventory_table.md`: the same, short, as posted on the issue. `check_numbers_run.txt`: `python check_numbers.py` on main ad23a3a8 (22 s, 2423 of 2423 pass). `check_docstrings_and_files.txt`: each check's docstring and the
  file names found in its source.
- `scripts/`: the scripts that made the inventory (`cn_extract.py` the check list by ast, `inventory.py` the first lookup, `addcommit.py` the commit that added each stored file and the scripts changed with it, `usage.py`
  the producers' usage lines, `inventory2.py` the rule, `inventory3.py` the hand-resolved producers and the CSV, `closure.py` the import closure and census). They read win2's scratch files by absolute path; the CSV is the record.

## audit/ (step 2, 4 Dec 2026)

The instrumentation is `solver/proof/float64_audit.py` on branch `wip/i1175-audit` of choptuik-large-d (bar and scope committed first, 1df4492d, before any run on a repository script; code 1100c7b2). Scope as t5 ordered it
(hc of 4 Dec): the issue's list, scipy's `solve`, `lstsq` and `lu_*`, BLAS products and numpy reductions (references exact), `scipy.optimize` and `scipy.integrate` as tolerance rows, `check_numbers.py` as a script.

- `selftest/`: `clean.txt` (32 checks, exit 0) and, for each of the 11 families switched off with `--mutate=FAMILY`, the run that must fail (`mutate_*.txt`); `exit_codes.txt` has every exit code (clean 0, every control 1).
  The checks: wrappers return numpy's bits; three planted errors (a Vandermonde fit of cond 1e16, an FFT with a small bin under a 1e12 larger signal, a cancelling Chebyshev sum) are reported as the routine's own result
  gives them; 51 routines on well-conditioned cases (real and complex, numpy and scipy, `@` and `.dot` through the hook) agree with their references to 1e-12, which tests the references themselves; tolerance rows
  have the arguments given and the defaults.
- `pilot_check_numbers/`: `check_numbers.py` run under the audit (`cn_audit.log`, `cn_audit.json`: every site, its calls, audited calls, largest error, condition number and the rows kept; `via` names the check): 21.1 s against 15.9 s
  plain, stdout identical to the plain run, 2423 of 2423 pass. A pilot of the instrument, not step 3: the table of step 4 is built from the step-3 runs.
- `small_scripts/`: `solver/final_fit.py --range`, `hp/lowD_logslope.py`, `solver/formula_all.py --exact` under the audit (stdout identical to the plain runs for the first two).

## runs/ and table/ (steps 3 and 4, 4 Dec 2026)

- `runs/`: every run of step 3 (117): `specs.txt` (name | working directory | cap | script | arguments; `@RAW@` is the sparse raw checkout, `@OUT@` this folder), `run_one.sh`, and per run `NAME.log` (the audit's log), `NAME.json` (its sites: calls, audited calls, largest error,
  median, 90th percentile, last call, the aggregate by calling chain, the kept rows), `NAME.out` and `NAME.err` (the script's own), `NAME.exit`, `NAME.time`. `plain_compare*.txt`: the same run without the audit, exit codes and stdout compared (109 pairs).
  `chain.sh`, `plain_chain.sh`: the stage scripts of K 19 to 22 in their order. `superseded/`: the first, unordered runs of those stages and the first runs of four long scripts with an earlier version of the audit. `not_run.json`: why a producer has no valid run.
- `table/`: `float64_audit.csv` (the table of step 4, also `data/float64_audit.csv` on branch `wip/i1175-audit`), `scripts.csv` (one row per run), `items.json` (every item of `check_numbers.py`), `cn_audit.json` (the pilot: `check_numbers.py` under the audit),
  `outdiff_run5.json` (regenerated files against the committed ones), `build_table.py`, `gen_step3.py`, `outdiff.py`, `export_items.py` (the scratch versions; the table script of record is `solver/proof/float64_audit_table.py`).
- Slips: my first parallel run of the stage scripts broke their order (superseded); two commands of this session wrote to or removed `/tmp...` at the drive root (denied, nothing written); one sparse-checkout command ran in the wrong worktree (restored, see the #1169 notes).

## runs2/ (the table on current main, 4 Dec 2026)

`runs2/` is the run directory of the table in `data/float64_audit.csv` on branch `wip/i1175-audit` (rebased on main 5f6039a5): the 117 runs, 64 of them rerun on newer main; `runs2/RERUN.txt` says which and how to rebuild the table from it.
