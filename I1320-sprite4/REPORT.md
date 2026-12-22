# Report on #1320: one exact-D reader for the Delta tables, with a lint

Start 2026-12-22 02:16 UTC (`~/out1320/start.txt`), report written from `date -u` readings of that session.

## Verdict

Done, with two data files left for you to decide.

- `hp/dd_parts.py` has `D_exact(row, kind=None)` (a Fraction) and `D_mp` (an mpf). Unknown kinds raise. Eight controls fail as they must (exit 1).
- Of the 77 `.py` files that name `delta_all.csv`, `delta_qd.csv` or `delta_series.csv` (AGENTS.md says 53), plus the JSON that `sing_data.py` builds from them,
  7 readers took D as the wrong number for some row kind and now use `D_exact`/`D_mp`/`algfit.arb_D`. The other sites are listed with a reason
  (`~/out1320/sites.csv`, 40 rows, 10 of them "yes").
- The source check (S3 to S5) fails on a raw `float(r["D"])`, `mp.mpf(r["D"])`, `arb(..)`, `Fraction(..)` or `Decimal(..)` of a row's D in a file that opens a
  Delta table and is not named in `D_SITES`. Its controls `fit_source` and `fit_new` exit 1 and are in the CI job.
- Changing the readers moves stored outputs. I did not commit any stored output that moves by more than its last digit. Two repository files must change for
  `check_numbers.py` to stay green (below). They are on a second branch, `wip/i1320-dexact-data`, two commits on top of `wip/i1320-dexact`. On
  `wip/i1320-dexact` alone, `check_numbers.py --selftest` has 3 failing checks (the items are listed below).

## What D_exact reads

| row kind (column `kind`) | read as |
|---|---|
| direct, ladder_fit, chain_fit (alias chain), series, ladder (the points of `sing_data.py`) | the decimal of the D string |
| dd | `round(D, 6)` as a double |
| qd, kf21 | the double `float(D)` |
| pinned | the double `float(D)`. The rule says the pinned rows' D is untested, so they are read as `anm_run.py` reads a state without `D_str`. |

`delta_qd.csv` has no kind column (pass `kind="qd"`), nor does `delta_series.csv` (`kind="series"`).
On the stored tables D_exact equals `float(D)` on every dd, qd and pinned row (0 difference on 1263, 56, 835 rows) and differs on direct, ladder_fit,
chain_fit and series rows, by at most 3.1e-13 (ladder_fit, at D 5656.85), 2.5e-14 (direct) and 2.8e-14 (chain_fit, series). A decimal read of a dd or qd row (what `mp.mpf(r["D"])` does)
is up to 7e-15 from the double.

## Branch commits (`wip/i1320-dexact`, on origin/main 26792a40)

```
360c6e62 dd_parts: add D_exact, a row's D as its solve read it
ba432945 algfit: read the table's D rows through dd_parts.D_exact
6a420b02 eeg_gap: read the table's D rows through dd_parts.D_mp
c532ffc3 compare_published: take the Lagrange nodes' D from D_mp
28adfbe5 sing_core: take each point's D from dd_parts.D_mp
1040cdef negn_poscheck: take the table nodes' D from D_mp
4b84cdb2 sing_noise: take each point's D from dd_parts.D_mp
9c0d29c3 cut_compare: evaluate the refitted series at the rows' exact D
983d3f76 dd_parts: check that no file converts a table row's D raw
06d118dc ci: run the controls of dd_parts' D checks
78ce6e24 notes: describe D_exact and the source check on D in DD_PARTS
```

`wip/i1320-dexact-data` adds `eb3fb322 cut_compare.json: regenerate with the rows' exact D` and `fd30e7e5 float64_audit.csv: add the rows of the eight new parts_exact items`.
Patches: `~/out1320/patches/` (11) and `~/out1320/patches-data/` (2). Backups: the commits are in the shared repository's branches.

## Commands and results

| command (from the repository root unless stated) | exit | decisive line |
|---|---|---|
| `cd hp && python dd_parts.py check` | 0 | `dd_parts check: PASS` |
| same with `--mutate=text` | 1 | `FAIL P1 ... 40 of 40 rows differ` |
| `--mutate=source` | 1 | `FAIL S1 ... 1 lines` |
| `--mutate=d_decimal` | 1 | `FAIL D1 ... 16 of 40 differ` (the decimal rows read at the double) |
| `--mutate=d_dd` | 1 | `FAIL D1 ... 2 of 40 differ: dd 12.3456789, 250.0000004` |
| `--mutate=d_double` | 1 | `FAIL D1 ... 12 of 40 differ` (qd, kf21, pinned read at the decimal) |
| `--mutate=d_unknown` | 1 | `FAIL D5 ... read without raising: ['chain_fitx', '', None, 'DIRECT', 'kf', 'tilted']` |
| `--mutate=fit_source` | 1 | `FAIL S5 ... solver/quadform/algfit.py:611` (a raw line planted in a fit) |
| `--mutate=fit_new` | 1 | `FAIL S3 ... hp/_planted_fit.py:2` (a new file with a table and a raw line) |
| `--root=<export of origin/main>` | 1 | `FAIL S5 ... algfit.py:79; cut_compare.py (no D_exact); eeg_gap.py:48; compare_published.py:57; sing_noise.py:40; sing_core.py:45` |
| `python dd_parts.py audit` | 0 | `source scan: 0 remaining lines read a part with mp.mpf(text)` |
| `python wrap_prose.py --since origin/main` | 0 | `0 of 151 files gained prose lines over 120 since origin/main` |
| `python proof_status_lint.py` | 0 | `0 lines listed, 52 results in the reference` |
| `python check_links.py` | 0 | `1627 links checked, 0 broken` |
| `python make_doc_index.py check` | 0 | `check: pass` |
| `cd solver/proof && python check_la_sites.py` | 0 | `278 files ... 1240 sites, 1240 exempt` |
| `python check_numbers.py --selftest` on `wip/i1320-dexact` (log `selftest.log`) | not captured | `3201 of 3204 checks pass`; `3204 of 3204 checks reject a value shifted by one unit` |
| `python check_numbers.py` on `wip/i1320-dexact-data` (log `check_numbers_data.log`) | 0 | `3204 of 3204 checks pass` |
| `python check_numbers.py --selftest` on `wip/i1320-dexact-data` (log `selftest_data.log`) | not captured (nohup) | `3204 of 3204 checks pass`; `3204 of 3204 checks reject a value shifted by one unit`; 30 of 30 input mutations rejected; 0 items differ at 100 digits |

I installed `gmpy2` and `pyyaml` into `~/venv` with `uv pip install` (gmpy2 for the selftest, pyyaml to read lint.yml). sympy and multidouble were present.
`hp/import_precision.py` exits 1 here: (B) and (C) need `hpkernel`, which is not installed; (A) passes (22 modules, all through KNOWN modules). It was failing for that reason before my change.

### The three checks that fail on `wip/i1320-dexact` alone

1. `quadform_cut_compare` (133 of 134): `data/cut_compare.json` has 2 leaves that differ from the table made again. Cause: `algfit.load_points` now
   gives the chain_fit rows' exact D, so the stored cut series at the held rows (D 130 to 245.64) moves by 6.5e-8 of its value (the stored series' `max_miss` on D 130 to 245.64
   goes from 3.3891658e-11 to 3.3891655e-11, its `max_over_sigma` from 0.84729144 to 0.84729138). Fix: regenerated file, in `wip/i1320-dexact-data`.
2. `float64_audit_fresh` (3 of 5): `parts_exact` now has 13 items (D1 to D5, S3 to S5 are new), `data/float64_audit.csv` has 5 rows for it. Fix: the 8
   rows `float64_audit_table.py --refresh` makes, in `wip/i1320-dexact-data`. The refresh also wanted to change 2635 other rows in place (formula_table labels,
   gamma_points counts, the dinf_quotes label); I left those out, so this file was already behind `check_numbers.py` before my change.

My forecast was that the selftest would pass without changes (`~/out1320/forecast.md`); it was wrong on both points, since neither a new item count nor a changed stored plant was expected.

## What changed in each script (old code against new, on the repository's data)

Each "numbers differ" counts numbers in the output, not timings. Old code was run from a copy of `origin/main`'s file.

| script | rows it can read | what it did | run | numbers that differ | largest change | stored output |
|---|---|---|---|---|---|---|
| `solver/quadform/algfit.py` (+ `cut_compare.py` arb_D) | dd, qd, pinned, chain_fit | chain_fit rows into arb at the double | `A --data=real` | 214 of 705 in `A_real.json`; the log text is identical | 9e-11 of a value | `A_real.json` not committed. B, C and the plants were not rerun. |
| `solver/basics/eeg_gap.py` | dd (fit), direct and qd (EEG rows) | dd rows read at the decimal | `eeg_gap.py hp/data/delta_all.csv` | 137 of 896 | 3e-13 absolute (D 174, d18 column). The d18 limit 1.64389374462 becomes 1.64389374463. | in the raw-data repository only |
| `hp/compare_published.py` | all kinds | Lagrange nodes at the decimal | `compare_published.py` | 111 of 2331 in `delta_published_compare.csv` (66 `ours_Delta`, 45 `ours_err`, all `interp-dd`); `diff` and `within` do not change | 4.0e-13 at D 21.5 (its `ours_err` falls from 4.0e-13 to 5.1e-16); 3 rows move by more than 1e-15 | not committed |
| `hp/sing_noise.py`, `hp/sing_core.py` | dd, qd, chain_fit, ladder | point D at the decimal | `sing_noise.py` on a points file rebuilt from the tables (the table's direct rows stand in for the raw ladder records) | 68 of 558; 31 of those are at or above 1e-16 | a deviation changes by up to 6% (−4.11e-16 to −4.39e-16); the 4 flagged junctions stay the same 4 | the raw `data.json` and logs are in the raw-data repository |
| `solver/quadform/cut_compare.py` | dd, qd, pinned, chain_fit | held rows' D into arb | `cut_compare.py` (full, with refits) | 8 of 69 | 6.5e-8 of a value | regenerated on `wip/i1320-dexact-data` |
| `hp/i1107/negn_poscheck.py` | all kinds | table nodes at the decimal | not rerun: its input `OUT/<tag>.jsonl` is in the raw-data repository | | | |

`sing_core.load` on that points file: D differs on 1121 dd and 40 qd points, at most 7.0e-15; ladder and chain_fit points do not change.
Sigma floors of the singularity fits are 1e-16 to 2e-16 for dd and qd, so the dd and qd shift is a fraction of a sigma.

Quoted numbers (`git grep`): nothing quoted moves at its quoted digits except possibly `notes/LARGE_D_BASICS.md` 6.2 (see "wrong in the notes"). The
printed log of `algfit.py A --data=real` is the same; `check_numbers.py` quotes `cut_compare.json` only to two digits.

## Sites

`~/out1320/sites.csv`: file, line, use, kind of rows, reads D as, must change, why. Lines are those of origin/main.
What I took as "must change": the D goes into arithmetic at more than float64 precision (mpf, arb, Fraction) in a fit or a difference, and what it reads differs from
`D_exact` for some kind it can read. A float64 reader needs no change, since `float(D_exact)` is `float(D)` for every stored row. Sites that
need none: range cuts, string keys, row matches within 1e-6, plots, float64 interpolation, and readers that already follow the rule by their own code
(`track_c.py` DX and row_key, `formula_cut_score.py`, `formula_cut_refit.py`, `i1087/held_offset.py`, `trackb2/gate1_eps.py`). They are in `D_SITES` by name with the reason.
Those files stay as they are; `track_c.py` keeps its own reader (equal to D_exact on dd, qd and chain_fit), which a later change could replace with D_exact.

## Not done

- `negn_poscheck.py` and the raw `data.json` runs of `sing_*` were not rerun (raw-data repository not cloned here).
- `algfit.py` B, C and the plants, and `eeg_gap.py --at`, were not rerun.
- `hp/track_c_direct.py:75` keys the direct rows of the raw records by `round(float(D_str), 6)` and uses that as a fit abscissa, the defect #1229 fixed in `track_c.py`. It reads
  raw records, not the three tables, so I did not touch it. `hp/ladder_fit.py:954` rounds to 9 decimals the same way.
- Stored outputs not committed (they move by more than their last digit): `solver/quadform/data/A_real.json`, `hp/data/delta_published_compare.csv`
  (the rerun is in `~/out1320/dpc_new.csv`; the old code reproduces the stored file byte for byte), `solver/quadform/data/cut_compare.json` (on the data branch).
- AGENTS.md is unchanged; the proposed sentence is below.

## Wrong or stale in the notes (not fixed)

- `notes/LARGE_D_BASICS.md` 6.2 quotes chain − fit for d18 as +3.1e-14, +2.0e-12, +1.9e-11, +3.4e-11, +5.2e-11 (D 70, 100, 150, 175, 200) and d16 −9.5e-12 at D 100.
  `eeg_gap.py` on today's table gives, with the old reading: +3.02e-14, +2.21e-12, +1.99e-11, +3.41e-11, +5.00e-11 and −9.31e-12, and with the new reading
  +3.01e-14, +2.20e-12, +1.98e-11, +3.39e-11, +4.97e-11. The table matches neither.
- `notes/DD_PARTS.md` line 23 says `eeg_gap.py` "stays standalone and converts with `float()` on the line". It still converts the parts that way, but takes D from `dd_parts.D_mp` now.
- `delta_all.csv` holds no chain_fit rows today (the 343 are in `delta_replaced.csv`) and no `series` rows, though `dd_parts.in_series` and `track_c.py` name both kinds.
- AGENTS.md says 53 scripts read `delta_all.csv`; 77 `.py` files name one of the three tables, about 45 open one.

## Proposed AGENTS.md sentence (end of the "Stored D" item)

> In code, read a row's D with `dd_parts.D_exact(row)` (a Fraction), `D_mp` (an mpf) or `algfit.arb_D`, never with a raw `float(r["D"])` or `mp.mpf(r["D"])` in a fit or a
> difference; `python3 hp/dd_parts.py check` (S3 to S5) fails on a raw conversion in a file that opens a Delta table and is not named in `D_SITES` with its reason.

## Proposed findings row (352 characters of text, status *numerical evidence*)

```
| <a id="fNNN"></a>FNNN | 2026-12-22 | Seven readers took a row's D as the wrong number: dd, qd and pinned rows at the decimal (up to 7e-15 off the double they were solved at), chain_fit rows at the double (up to 2.8e-14 off). They now read dd_parts.D_exact. Their outputs move by up to 4e-13 (compare_published) and 6.5e-8 of a value (cut_compare). dd_parts check fails on a new raw reader. | numerical evidence | data | [#1320](https://github.com/nmoinvaz/choptuik-large-d/issues/1320) [#1224](https://github.com/nmoinvaz/choptuik-large-d/issues/1224) |
```

## Proposed issue comment

> #1320 is on `wip/i1320-dexact` (11 commits on 26792a40) and `wip/i1320-dexact-data` (2 more). `dd_parts.D_exact(row, kind=None)` reads a row's D the way its solve did (decimal for
> direct, ladder_fit, chain_fit and series; `round(D, 6)` as a double for dd; the double for qd, kf21 and pinned, which the rule says is untested). Unknown kinds raise.
> I read the 77 `.py` files that name the three tables and the JSON `sing_data.py` builds from them (`sites.csv`). Seven readers took D as the wrong number and now use D_exact:
> `algfit.py` and `cut_compare.py` (chain_fit rows into arb at the double), `eeg_gap.py`, `compare_published.py`, `negn_poscheck.py`, `sing_core.py` and `sing_noise.py` (dd, qd and pinned rows
> at the decimal, up to 7e-15 off). The rest are range cuts, keys, plots, float64 interpolation, or already follow the rule (`track_c.py`, `held_offset.py`, `formula_cut_*`).
> `dd_parts.py check` has the planted D checks (D1 to D5, four mutations) and a source check (S3 to S5, controls `fit_source` and `fit_new`); lint.yml runs the six controls.
> Reruns: `compare_published` moves 111 of 2331 numbers (at most 4.0e-13), `eeg_gap` 137 of 896 (3e-13), `algfit A real` 214 of 705 (9e-11 of a value), `sing_noise` 68 of 558 (a deviation by up to 6%, flagged junctions unchanged),
> `cut_compare` 8 of 69 (6.5e-8 of a value). I committed none of those stored outputs except `cut_compare.json`, on the second branch. That file and 8 rows of `float64_audit.csv` are needed for
> `check_numbers.py` to pass (3204 of 3204 there; 3201 of 3204 without them). Not rerun: `negn_poscheck.py` and the raw-data runs of `sing_*` (they need the raw-data repository).
> Aside: `track_c_direct.py:75` still rounds the direct rows' D to 6 decimals as a fit abscissa (#1229's defect); it reads raw records, so I left it. Proposed AGENTS.md sentence and findings row: `~/out1320/REPORT.md`.
