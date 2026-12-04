# Bar for the #1176 pilot (written 2026-12-04 before any run, dh170)

Main at 906de79c; hp/qd_window.py extended on branch wip/i1176-pilot (`--kfreeze`, `--plant`, defaults unchanged).
Kernel: venv choptuik-1169-bump-venv (hp at 154aa4ea, multidouble 6.8.0; no hp/src, Cargo.toml or python change since).

## Premise check

The `state` column of hp/data/delta_all.csv is empty for all 1199 dd rows (D 8.25 to about 67). Its 809 filled rows
are pinned rows at D 67.74 to 73.0. The dd rows' states are the 53 files of hp/data/states/ (one per integer D, up*
runs), whose meta D equals the row's D. So the rows are chosen by that match, not by the `state` column.

## Rows

| D | row | err (kind) | state | system |
|---|---|---|---|---|
| 10.0 | dd, run `up`, Delta 2.521078919561944483170335789551694 | 1e-16 (check) | hp/data/states/up_D10.0000.npz, sha256 6bb69db76301fc45 | M 48, 10 nodes, kc 60, no freezing cut |
| 40.020065 | dd, run `up7`, Delta 1.888451664490613837952880883599373 | 2e-15 (check) | hp/data/states/up7_D40.0201.npz, dc5f2053880e5494 | M 32, kc 420, kfreeze 13 |
| 70.114552 | pinned, T73 pin 5, Delta_full1 1.786708623588637743847247048126389 | 8.1e-17 (dd-qd gap) | T73/t73/pin5_D70.1146.npz, a50842b908a71177 | M 32, full system kfreeze 13 from the pinned state |

dd records of the first two (delta_dd.csv): |F| 6.5e-31 and 2.0e-26, max |dDelta/dF| 2.2e2 and 9.6e9. The err of a
"check" row is the size of the resolution and freezing-cut checks near its D, not the arithmetic's error.

## Tool

`hp/qd_window.py --mode full` (newton_qd, the quad-double Newton with the exact Jacobian and its quad-double LU, on the
full system at the state's D, its own Taylor plan at 1e-32): the method that made the rows of data/delta_qd.csv (kernel
rows) and T84-mac's Delta_full1 (notes/QUAD_DOUBLE.md 12.4-12.5). `scan_qd.py` needs a start state and a D range,
and its solve_at is the same newton_qd call. The octo-double corrector (`anm_run.py --corrector od`) is used only if
quad-double stalls above |F| 1e-44 (scan_qd's tol_accept). Threads 2, `nice -n 10`, 1 h per D (timeout), 3 h in total.

## Bars (each can fail)

- B0 (converged): newton_qd converges (|F| <= 1e-50) or stalls with |F| <= 1e-44. Otherwise: octo-double, or reported
  as not polished.
- B1 (the issue's bar): |Delta_polished - Delta_stored| <= err of the stored row. Failing rows are reported as
  discrepancies and not overwritten.
- B2 (planted, detected at its size): the state with s = +10 x err added to its Delta component is polished the same
  way. (a) its first step's dDelta equals -s to 1e-3 relative; (b) its polished Delta equals the unplanted
  polished Delta to 1e-24; (c) B1 applied to the planted polish against the planted start (Delta_stored + s) must FAIL
  (|difference| = s > err). A planted B1 that passes means the check cannot see the perturbation: exit 1.
- Information, not a bar: the linearised shift max |dDelta/dF| x |F_stored| (delta_dd.csv) against the measured shift
  (the row err above covers discretisation checks as well, so B1 is loose by design).

The polished row's err would be the larger of the last step's |dDelta| and |polished (stored start) - polished (planted
start)|: a starts spread, an estimate, not a bound (as the "starts" err of delta_qd.csv). The floor term
max |dDelta/dF| x |F_final| is quoted beside it where max |dDelta/dF| is known.

`check_bar.py` applies B0-B2 to `pilot.jsonl`; `check_bar.py --selftest` plants a B1 check on the unplanted records
(shifting their Delta by 10 x err) which must fail, and a B2 check on a polish that returns its input, which must fail.

## Addendum B3 (written 2026-12-04 21:19 UTC, before its run; B2 stays as it is)

B2 failed at D 70 at every plant tried (+10, +2, +0.1, +0.01 and +0.001 x err; |F| at the end 2.6e-11 to 6.3e-18, not
monotone in the plant). A plant on Delta alone leaves the soft direction of the system: the stored state has |F| 8.5e-29
while its polish moves Delta by 6.4e-17, so J times (polished - stored) is about 0. B3 plants along that direction, so the
start stays near the valley floor.

- B3 start: z' = P + c (S - P) over every component, formed as an exact sum, with S the stored state (inputs/), P its
  unplanted polish (states/pin5_D70.1146_full.npz) and c = 10 x err / (Delta_S - Delta_P), so that Delta' - Delta_P = +10 x err.
- B3a (construction): the realized Delta' - Delta_P equals +10 x err to 1e-9 relative, computed from the saved file, and the
  construction at c = 1 returns S and at c = 0 returns P, array for array.
- B3b (the bar): newton_qd from z' converges (B0) and its polished Delta equals P's Delta to 1e-24 (B2b's criterion).
- B3c: B1 of the polish against the planted start (Delta') must fail (|difference| = 10 x err > err); trivially true,
  recorded.
- Control: a construction at -c (the wrong sign) must fail B3a, and a polish that returns its input must fail B3b
  (check_valley.py --selftest).
- Status: a control added after B2 failed. It does not replace B2; the report states both.

## Addendum B4 (diagnostic, written 21:23 UTC, 12 s after the four runs started at 21:23:34; no bar)

B3 failed as well (start |F| 1.7e-17, one step, stalled; see rec_D70v). To find the plant size the D 70 full-mode polish
recovers at all, the plant is added to P, the polished state, at 8.1e-24, 8.1e-22, 8.1e-20 and 8.1e-18 (rec_D70P*).
A plant is recovered when the run converges and its polished Delta equals P's to 1e-24 (B2b's criterion). The largest
recovered plant is the detection limit of a planted control at D 70; if none is recovered, no planted control of the
full-mode polish exists at D 70 and the polished D 70 value rests on B0 and B1 alone.
