# I361-const-sprite: the constants under Lemma U for every order, and for an interval of omega

Machine: Fly sprite choptuik-sprite4 (8 vCPU, x86-64 Linux), python-flint 0.9.0, 2026-12-23.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

- `agent/`: `derivation.md` (the reviewer's own proof, written before reading the note's), `forecast.md`, `REPORT.md` (every command), `logs/`, the scans' CSVs, `patches/`.
- `t5_reruns/`: the 15 commands of the report run again from a fresh worktree, one `.out` each; `scan.csv` equals `solver/proof/data/route3_const_interval.csv`.
  `kchk.py`, `kchk3.py`: why the smallest K here (4.0486) differs from `proof/lemmaU_review.md` (4.033): with that review's Psi this code gives 4.0333.
