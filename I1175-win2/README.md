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
