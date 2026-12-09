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

## Result (2026-12-09)

Plants: `a10/plants_table.out` (pooled reading; the controls did not fire, see readings.md). Real data: `a10/real/report.md`.
P, Pinf, R2 only. Chosen by the registered rule: P (RMS r 2.06, |r| <= 3 at 89.0% of the 118, below 95%): main stays on A7.
Scripts: `scripts/`; python-flint 0.9.0, FLINT 3.6.0.
