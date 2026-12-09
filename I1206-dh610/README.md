# I1206-dh610: #1206 Amendment 10, the cut formula refitted with the full solves of D 74 to 215, forms P, P-inf and R(m)

Machine: dh610 (Fedora, i7-12700, 20 threads), session claude-me2. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1206
(Amendment 10: https://github.com/nmoinvaz/choptuik-large-d/issues/1206#issuecomment-7533697257).

Code: branch `wip/i1206-a10` of the code repository (worktree `choptuik-1206-a10` at main ba27c49e1); `scripts/` here holds the same files.
`scripts/final_a7.py`, `scan_lib.py` and `hp/formula_cut_refit.py` are unchanged copies. python-flint 0.9.0, FLINT 3.6.0, Python 3.14.10,
numpy 2.5.4, 256 bits. Environment: `HP_DIR=<worktree>/hp D_READER=exact OPENBLAS_NUM_THREADS=1`.

Layout:
- `repro/`  step 1: `final_a7.py` at data commit 36a689988 against A8's K 48 and K 56 JSONs (all coefficients equal).
- `census/` the rows at ba27c49e1 (1411: dd 1236, direct 164, tilted 11).
- `a10/plants/` step 2: one JSON per (plant, seed, form); `a10/plants_*.csv` the tables.
- `a10/real/`  step 3.
- `readings.md` the readings fixed before the plants were run.
- `a10p/` the final fits of form P at K 48 and K 56 (`refit_K*.json`, `.log`), the check of main's evaluator (`p0check/`), written by `scripts/a10p_finalize.py` into the code repo's `hp/data` (branch `wip/i1206-a10p`, head 89393050).
