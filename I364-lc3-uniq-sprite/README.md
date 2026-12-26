# I364-lc3-uniq-sprite: uniqueness of Lemma LC(3) for every n >= e^15

Machine: Fly sprite, x86-64 Linux, 8 cores, 8 GB; python-flint 0.9.0, FLINT 3.6.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364
Note: proof/LC3_uniq.md; program: solver/proof/lc3_uniq_check.py; table: data/lc3_uniq.csv.

- `f1.*`, `f2.*`, `f3.*`: `intervals` on groups 0 to 3, 4 to 6 and 7 to 8 (records and logs). `g0`, `p1` to `p3`: first runs.
- `lip15.log`, `lip20.log`, `repro.log`: the older program's matrices at ln n = 15 and 20, and the check that they come back.
- `factors.log`, `tail.log`: the directions of the 2739 numbers, and points beyond e^201.
- `mut_*.log`: the six controls, each exit 1.
- `rerun/`: the whole check again from a clean checkout with a new cache, in one call: records, logs, table.

The cache (672 files of exact numbers, 210 MB) is not stored: `intervals --cache=DIR` writes it again in about 25 min on one core.
