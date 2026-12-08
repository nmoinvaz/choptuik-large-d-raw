# I1231-mm5/enter: how the lifts would enter hp/data/delta_all.csv

Machine mm5 (Mac mini M5 Pro), 2026-12-08, order step 3 of #1231 (https://github.com/nmoinvaz/choptuik-large-d/issues/1231).
Code: branch `wip/i1231-lift-rows` (53d2414b, on origin/main b160eb04), not merged. Raw inputs: raw 50b871ae2.

## 1. How the low-D rows get in

```
raw  <task>/*points*.jsonl, relayout npz     hp/data/lowD_dd*.jsonl
        │                                           │
        └──────────────► export_lowD.build() ◄──────┘        one row per (D, M); same (D, M): smaller |F|
                               │
                    hp/data/delta_dd_lowD.csv                best = largest clean M, change_from_lower_M
                               │
                         export_dd.py                         best row per D, run name lowD-M<M>
                               │                              err = |change_from_lower_M|, err_kind dM
                    hp/data/delta_dd.csv                      (dM neighbours where one M only)
                               │
                  export_delta_all.dd_rows()                  kind dd, source data/delta_dd.csv:lowD-M<M>
                               │                              M = the number in the run name
                    hp/data/delta_all.csv, delta_err_terms.csv
```

The reader is `export_lowD.py`. It reads the `*points*.jsonl` of the folders in `RAW_TASKS` (T82-win, T100-win2, T105-win2,
I343-win2, I945-win2/leg), one file of I1149-macm3, and the relayout states of I766-win and I775-win. No I1231 folder is
read today. `best` is the largest clean M at a D.

## 2. Proposal

| What | Choice |
|---|---|
| Folders | `I1231-dh170`, `I1231-dh370`, `I1231-macm3`, `I1231-mm5`, file `out/lift_D<D>_points.jsonl` (`LIFT_TASKS`) |
| Kind | stays `dd`. No new kind. Source `data/delta_dd.csv:lowD-M<M>`, M of the lift |
| err, err_kind | `dM`: \|Delta(M) − Delta(next lower M)\|, an estimator (not a bound), as every dd low-D row has it |
| Value of a lift | its pass 2 record, `converged` true, \|F\| ≤ 1e-25 (or the floor rule) |
| Pass 1 only | listed in `delta_dd_lowD.csv` as `provisional: pass 1 only, pass 2 did not converge`, never a value |
| Pass 2 not converged | no row (`export_lowD` skips every record with `converged` false) |
| seconds | pass 1 + pass 2 Newton seconds of the record, not the ladder's total |
| delta_all rows that change | 30 D, in `changed_rows.csv`; no kind changes, no D added or lost |

Why the points file and not `lift_D<D>.jsonl`: the lifts of D 3.06875 (dh370) and D 3.11875 (macm3) converged and
died at the timing step, so they have no final record. Their pass 2 records are in the points file only.

Why `pass 2 only`: a reader of every record keeps the smaller |F| at a (D, M). At D 3.35, M 192 (I1231-dh170) pass 1 has
|F| 3.7e-30 and pass 2 4.5e-30, so pass 1 would win. Pass 1 and pass 2 differ in Delta by 0 to 1.7e-19 (compare/),
far below every err here, but the rule must not depend on that. Four (D, M) have a pass 1 only (below).

## 3. The 30 rows that change

`changed_rows.csv`: D, M and Delta, err, err_kind, err_class, seconds, published_diff, old and new. Taken from
`export_delta_all`'s own functions (`emulate_dd.py`).

| Quantity | Value |
|---|---|
| Rows with a new best M | 30 of 1263 dd rows; 9 from D 3.0475 to 3.15, 21 from D 3.175 to 3.8 |
| M steps (old → new) | 160→256 ×7, 80→160 ×6, 320→384 ×3, 128→256 ×3, 384→512 ×2, 256→384 ×2, 256→320 ×2, 192→256 ×2, 192→320, 160→320, 128→160 |
| \|Delta_new − Delta_old\| | 2.2e-16 to 6.9e-10 (the largest at D 3.72, M 80 → 160) |
| \|Delta_new − Delta_old\| / err_old | 5.0e-6 to 0.53, median 0.0036; equals the r of `compare/compare.csv` on all 30 top-M rows (to 0.2%) |
| err_new / err_old | 4.4e-11 to 0.05, median 4.2e-6 |
| err_new largest | 5.4e-12 at D 3.175 |
| err_kind | `dM` → `dM` ×24; `dM neighbours` → `dM` ×6 (D 3.72 to 3.8; err_class estimator → cross-check) |
| published_diff | 5 rows change, all against EEGJ2026 (D 3.175, 3.72, 3.74, 3.75, 3.76; for example 2.14e-10 → 2.09e-10 at D 3.175); no published_match flips |
| seconds | rise at some D (D 3.175: 1287 → 9658) and fall at others (D 3.72 to 3.8: 1077 to 1807 → 450 to 595) |

Not changed: 32 D have lift records (`lift_records.txt`): 30 change and 2 do not, D 3.08125 and 3.0875 (pass 2 stalled at the
floor, |F| 1.4e-28 and 1.2e-28, only a provisional pass 1). The 8 mm5 D of the order with no points file also stay: D 3.04315 and
3.04335 (rc 142 cap), D 3.04355, 3.04375 and 3.044375 (running), D 3.045, 3.05625 and 3.0625 (never started). D 3.7 is in no list.

README lines that quote a low-D M and would need text once the rows are in (none edited here):

- line 454, the table row "3.04375 (the T105 leg, M = 384, Δ = 2.436459)", once the M 512 lift of D 3.04375 converges;
- lines 415 to 416, "M = 80 alone at D ≥ 3.7, where M 80 → 96 is 1.2×10⁻⁹", and 419 to 420, "the step from M = 80 to 96", which
  describe the plot of `delta_dd_lowD.csv`; the plot needs regenerating and these two reading again;
- lines 394 to 398 (the maximum from `lowD_max.py`, M = 80) do not change: that script reads its own file.

## 4. New rows of delta_dd_lowD.csv

174 → 232 rows: 54 clean (macm3 38, dh170 12, dh370 3, mm5 1) and 4 provisional (dh370 D 3.08125 M 384, 3.0875 M 384,
3.1 M 512, dh170 D 3.125 M 384). None removed, no (D, M) shared with an older row. The 65 D listed and the 64 resolved are the
same before and after. `gamma` is empty on every lift row, and every reader of that column skips an empty one
(`export_gamma.py`, `compare_gamma_published.py`).

## 5. Controls (controls.txt)

| Check | Expected | Result |
|---|---|---|
| unmodified exporters, raw 50b871ae2, rebuild `delta_dd_lowD.csv`, `gamma_tau_lowD.csv`, `delta_dd.csv` | no diff | no diff |
| `emulate_dd.py` on the committed CSVs against the committed `delta_all.csv` and `delta_err_terms.csv` | 0 cells differ | 1263 dd rows, 0 cells |
| `export_lowD.py --verify_lifts` | exit 0 | 54 of 54 clean lift rows are a converged pass 2 record |
| `--mutate=lift` (records as they are) | exit 1 | 1, five rows (3.08125, 3.0875, 3.1 M 512, 3.125 M 384, 3.35 M 192) |
| `--verify_picks`, `--verify` | exit 0 | 224 of 224 tails, 45 of 45 cells |
| `--mutate=pick`, `--mutate=tau_gamma`, `--mutate=signchanges` | exit 1 | 1, 1, 1 |
| 13 `check_numbers.py` checks that read the low-D tables, with the new CSVs | as before | 13 of 13 pass, same counts as with the committed CSVs |

The 13 checks (`checks_committed.txt`, `checks_with_lifts.txt`) were run by importing `check_numbers` and calling each check
(`evaluate(fn())`) on the committed CSVs and on the new ones: data_points, formula_dd, t79_values, lowD_305, lowD_limits,
published_gamma, dd_unconverged, lowD_37_steps, lowD_formula_bound, loader_exact, gamma_35, table_errs_all, d4_ladder. Not the
whole file, and not `--selftest`.

## 6. Not done here

- `delta_all.csv` and `delta_err_terms.csv` are not regenerated: `export_delta_all.py RAWDIR` needs the whole raw-data
  clone, which this machine's live clone does not hold (empty index). The rows in `changed_rows.csv` are what the
  exporter forms for the 30 D from the same functions. The machine that has the full clone runs
  `python3 export_delta_all.py RAWDIR` and then `--verify` and `--mutate=dd`, and compares with `changed_rows.csv`. The
  series fit is not touched: `dd_parts.in_series` takes dd rows from D 8.25 only.
- README, notes/LOW_D.md and the papers are not edited. README line 454 is the one sentence that goes stale, on D 3.04375.
- No fit and no solve was run. `lowD_max.py` reads its own file (`lowD_dd_local_max.jsonl`) and does not change.

## 7. Decisions for t5

1. The three floor-stalled lifts (dh370 D 3.08125 and 3.0875 at M 384, D 3.1 at M 512; pass 2 |F| 1.4e-28, 1.2e-28, 2.1e-28) are
   not values. compare/ grades them OK (r 0.0034, 0.0038, 0.0019). To count them, `floor_ok` would have to accept a record without
   `dDelta_est` (pass 2 does not write it when it stalls). That changes a rule of #945. Left as is.
2. `seconds` of a lift row is the Newton seconds of pass 1 and pass 2 at its M. The ladder's cost below it is not in it, so the six
   D 3.72 to 3.8 rows show fewer seconds than before (595 against 1099 at D 3.78) and the table's `seconds` is no longer one
   cost per row.
3. For 10 of the 30 D the new best's next lower M is the old best, so err_new is the old best's departure from the new one. For
   the other 20 a lifted M lies between the two, and err_new is the new best's departure from that M (an estimator, as before).

## Files

| File | What |
|---|---|
| `changed_rows.csv` | the 30 rows, old and new |
| `export_lowD.diff` | the code change to `hp/export_lowD.py` (139 lines), also in the commit 53d2414b of `wip/i1231-lift-rows` |
| `controls.txt` | output of every `export_lowD.py` check, with the return codes |
| `emulate_dd.py` | the dd rows of delta_all.csv from `export_delta_all`'s functions, with the control against the committed table |
| `checks_committed.txt`, `checks_with_lifts.txt` | the 13 checks on the two sets of CSVs |
| `lift_records.txt` | every record of the 4 folders' points files: pass, converged, \|F\|, dDelta_est, tails, whether a final record exists |

## Reproduce

```
R=$(mktemp -d)
git -C <raw repo with history> archive 50b871ae2 T82-win T100-win2 T105-win2 I343-win2 I945-win2 I766-win I775-win \
    I1149-macm3 I1072-dh370 I1078-win2 I1078-dh370 I1231-dh170 I1231-dh370 I1231-macm3 I1231-mm5 | tar -x -C $R
git -C <code repo> worktree add -b wip/i1231-lift-rows <dir> origin/wip/i1231-lift-rows
cd <dir>/hp && python3 export_lowD.py --raw $R && python3 export_dd.py --raw $R && git diff --stat
python3 export_lowD.py --raw $R --verify_lifts; python3 export_lowD.py --raw $R --mutate=lift   # 0, then 1
python3 emulate_dd.py <dir>/hp /tmp/dd_rows.csv                                                 # 0 differ on the committed CSVs
```
