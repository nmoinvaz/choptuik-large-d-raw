# #1229: track_c.py keys rows by round(D, 6)

DRAFT. Machine: Fly sprite, Sonnet 5.5. Base: main at 583f1b1b (= origin/main by `git ls-remote`, 2026-12-05 20:5x UTC).
Nothing committed, pushed or posted. Scripts and outputs in `~/out1229`; code changes uncommitted in `~/w1229`.

## Pass rules (written before the runs they govern)

Common: D of a table row is read as `Fraction(Decimal(s))` or `mp.mpf(s)` from its string wherever a difference below 1e-15 matters.
Runs under `nice -n 10`, at most 3 processes, each under 20 minutes.

**B0, baseline reproduces the stored table.** On an unpatched export of 583f1b1b, `cd hp && python3 track_c.py csv --out=F` gives a file
`cmp`-equal to the stored `hp/data/delta_series.csv`. If not, stop: "the old value" is not defined.

**B1, baseline checks.** `hp/checks_partial.py --root=<export>` on the unpatched export: every available item passes
(`hopf_law` is unavailable here: no hpkernel).

**K, the key rule** (`keys_check.py`, patched vs unpatched `track_c.load_real()`):
- K1: every dd and qd key equals `float(D string)` of its row, and equals the old key (the rounding did nothing to them), or the
  differences are listed.
- K2: every chain_fit key equals `float(D string)`, carries its string, and `exact()` of it equals `mp.mpf(string)` at 60 digits.
- K3: the key sets differ exactly at the chain_fit rows with `round(float(D), 6) != float(D)`. #1224 claims 12 rows (D 239.03-245.64).
- K4: the number of rows per kind is equal in both (no key merged or dropped).
- Control K: with `--mutate=round6` the patched keys equal the old keys, so K3 must fail.

**R, the rerun.** `cd hp && python3 track_c.py csv --out=F` on the patched tree.
- R1: the rows of F that differ from the stored file are listed with their old and new Delta and E. The 16 series rows, the 153 chain
  rows and the limit row are expected to move (#1224: 170 rows). Agreement with `~/out1224/runs/delta_series_kind.csv`
  (#1224's independent implementation, `exact_d.py`; shares the tables and `track_c.py`'s fit code) is reported as byte-equal or by the
  largest difference. A difference above 1e-17 in Delta, or any in E, is a discrepancy and is reported.
- R2: Delta(250), Delta(300), Delta(400) and the limit move by the amounts #1224 gives (-2.7e-12, -1.8e-12, -3.3e-12, -4.8e-11) to
  two digits. Any other value is a discrepancy and is reported.

**C, the control that must fail** (the fix with chain_fit keys rounded again, `track_c.py csv --mutate=round6` or
`--mutate=round6:<D string of one row>`):
- C1, all 12 rows: F is byte-equal to the stored (old) `delta_series.csv`.
- C2, one row (the chain_fit row with the largest |round(D, 6) - D| x |dDelta/dD| / err of the input rows, chosen from the table
  before the run): in a tree with that F as `hp/data/delta_series.csv`, at least one of the 14 `check_numbers` items that fail
  under the fix (`proposed_readme`, `series_rows`) passes again, that is, lies within its unit of the old quoted value. If none does,
  the control is NOT met by one row; I then run the other rows one by one and report each.

**N, the moved numbers.** `hp/checks_partial.py --root=<tree with F>`: the failing items are listed (file:line of the
quote, old, new, change in units of the quoted E). The list is complete only if a grep of the repository for each old quoted digit
string finds no other place; each other place is added with its file:line. Items pass or fail under the checks' own units; the
sentence "within E" is judged by |new - old| / E_old.

**T, the text diff.** After applying the proposed README, notes and `check_numbers.py` edits to a COPY of the tree (never in `~/w1229`),
`hp/checks_partial.py --root=<copy>` passes every available item that passed on the baseline. The copy is deleted afterwards (moved to Trash).

Amendments to these rules, if any, are logged below in the order made.

**A1 (added after the grep of the old quoted strings, before the runs it governs): downstream of `track_c.load_real`.**
`hp/track_c_fold.py` (#835) fits through `track_c.load_real`, and `check_numbers.track_c_fold` quotes its stored `hp/data/track_c_fold.json`
(README.md "coefficient above 2.5–3.3×10⁻¹⁰", notes/LARGE_D_WALL.md "the real data's 2.74σ"). A full rerun is 11 D*_p, about 1 CPU hour:
not light. Instead one D*_p, 259.903 (the chain's fold, also the one that holds `chain_fold`), on the unpatched export and on the patched
tree, `python3 track_c_fold.py run --Ds=259.903 --out=F`, two processes. Pass rules:
- F1: each run's own checks hold (a = 0 reproduces the stored rows to E; the chain's fold is flagged; both bounds verified).
- F2: the patched run's `reproduce_diff` (|its a = 0 estimate - the stored `hp/data/delta_series.csv` row|) is below 1e-25 at D 300, 400
  and the limit, with the regenerated csv in the tree. Control: the same estimates against the OLD csv (read from the unpatched export) differ
  by more than 1e-13 at D 300 (the shift of Delta(300)), so the 1e-25 bar can fail.
- F3: what moves is reported as old (unpatched run), new (patched run) and the stored json's value, never the stored json against the
  new run alone: the stored json predates the dd_parts reading of #1165 (its Delta(250) is 1.68495520594937 where today's unpatched code
  gives 1.68495520594999688).

**A2 (after the 259.903 runs took 88 s, not the 6 minutes I estimated): the full fold run.** Each run of `track_c_fold.py run` (all 11 D*_p) is then
about 9 minutes, light enough. Both trees, the unpatched export and the patched worktree, `python3 track_c_fold.py run --out=F` (no `--Ds`).
Pass rules as F1 to F3, for every D*_p; in addition the 16 items of `check_numbers.track_c_fold`, evaluated on a tree whose
`hp/data/track_c_fold.json` is the new file, are listed with old quoted, new value, pass/fail. A1's single-D*_p runs are kept as a first look.
