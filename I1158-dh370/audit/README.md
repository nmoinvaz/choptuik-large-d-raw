# I1158-dh370/audit: every stored output under solver/proof, rerun at main and compared with the stored file

Machine: dh370-fedora (Fedora, i7-8700, one process per run, `nice -n 10`, `OPENBLAS_NUM_THREADS=1`). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1158

Code under test: `wip/i1158-audit` at b28418ba (origin/main 8fd4c93b plus the part-1 regenerations). Python 3.14.10, numpy 2.5.4, python-flint 0.9.0,
FLINT 3.6.0. Runs 2026-12-03 and 2026-12-04 (UTC): 166 units, 1.84 h of unit time, every exit as expected.

Each unit is one command from `solver/proof` with the outputs it writes. `audit_run.py` runs a unit in a private tree of symlinks
to a `git archive` of the checkout, so every output is written as a new file and every other file is read as stored, and compares each
output with the checkout's stored file (`step5_compare.load_leaves` for JSON, text lines with numbers compared by relative size,
timings ignored). Chained units (`b7_*`, `b8m_*`) run in order in a work copy, so each reads its predecessor's new output.

- `audit.tsv`: one row per stored file (530: 447 outputs and 83 `review_*/` records). Columns: file, family, bytes, inventory step,
  status, size of the difference, note (the cause where one was found), unit, command, documentation, commit that last changed it.
  Status is one of `equal`, `differs`, `not reproducible`, `skipped`, `inventory` (in `step5_inventory`, compared with F3 only), `listed`.
  `classify.err` holds the per-family counts. `mk_groups.py -v` groups the `differs` and `not reproducible` rows by cause.
- `outputs2.tsv`: the stored outputs with the command line that made each, from its log, record or the notes. `inv_f3.tsv`: the
  inventory's outputs compared with F3 (`I1159-dh370/step5-F3`, commit 2ab9d5f4, not an ancestor of the branch, so a comparison with it
  says nothing about main). `eq.txt`, `nonin.txt`, `review_files.txt`: the lists the classification starts from.
- `results/<unit>.json`: command, exit status, seconds and the comparison of each output. `results_old/`: earlier forms of units whose
  first command was wrong or incomplete (`results_old/superseded/` holds the wrong forms and their outputs, each named for what was wrong),
  kept because the reason is part of the record.
- `new/<unit>/`: each unit's new outputs (`/` in a path written as `__`); `new/chain/`: the new outputs of the chained units.
- Scripts: `audit_run.py` (the runner), `units_a.py` to `units_k.py` (the units), `recompare.py` (redo the comparisons from `new/`),
  `showdiff.py`, `difleaves.py`, `listres.py`, `classify.py` (writes `audit.tsv`), `mk_table.py`, `mk_groups.py`, `inv_f3.py`,
  `contain_f3.py`, `list_outputs.py`, `b8_compare.py`. `audit_run.py` and the units expect a checkout of the branch and
  `~/Source/venv-i800/bin/python`; the scripts' paths are at the top of each file.
- Rerun the table: from this folder, `~/Source/venv-i800/bin/python classify.py > audit.tsv 2> classify.err` (the default checkout is
  `~/Source/choptuik-1158` at b28418ba; the second argument is the F3 folder). It reads `results/` and `new/` and reproduces both files byte
  for byte.
