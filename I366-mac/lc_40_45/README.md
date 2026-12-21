# I366-mac/lc_40_45: the B8 side of the chain in the light-cone gauge between ln n0 = 40 and 45, and four code gaps of the B8 scripts

Machine: Nathan's MacBook Air (Apple M5), macOS 27.0.1. Python 3.14.7, python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366. Branch `wip/i366-lc4045` of the main repository.
Every run is one process under nice 10, one at a time.

## Forecast (written 2026-12-21 18:47 UTC, before any run of the scan)

`forecast.py ../lc_chain` (output `forecast.out`) reads the stored rows at ln n0 = 40, 45 and 50 of `../lc_chain/`.
Its form: delta_Phi of (H8)(ii) is remainder + series + eta (`b8m_h8.py`'s parts). The series and eta parts are
interpolated linearly in ln n0. The remainder part is interpolated log-linearly between 40 and 45,
R(L) = R40 (R45/R40)^((L - 40)/5); its stored rate is d ln R / d ln n0 = -0.200, so R goes like n0^(-1/5). Lemma LC's
theta is extrapolated linearly from 45 and 50, and d0 is the stored 3586305.5 of 45 and 50 (it comes from the bands
N0, Na and L).

| ln n0 | Lemma LC, arc | B8 arc, `--d0=1e7` | delta_Phi (delta_ref 200) | (H8)(ii) |
|---|---|---|---|---|
| 40 | closes, d0 3.586e6, theta 0.0487 | closes (stored) | 358.117 (stored) | fails (stored) |
| 41 | closes, d0 3.586e6, theta 0.0486 | closes | 307.07 | fails |
| 42 | closes, d0 3.586e6, theta 0.0486 | closes | 265.28 | fails |
| 43 | closes, d0 3.586e6, theta 0.0485 | closes | 231.07 | fails |
| 44 | closes, d0 3.586e6, theta 0.0484 | closes | 203.06 | fails |

So the forecast is that the B8 side holds first at the integer ln n0 = 45, as now; by this form delta_Phi crosses 200
at ln n0 = 44.12. Scoring: each cell is a hit if the verdict matches; a delta_Phi is a hit if it is within 1% of the
run's value, and theta within 0.0005.

## Result (runs 2026-12-21 19:04 to 19:09 UTC, at a1da6cfd)

`scan.sh` (from `solver/proof`), then `score.py . ../lc_chain` (`score.out`). The row 40's B8 and (H8)(ii) are the
stored ones of `../lc_chain/`.

| ln n0 | Lemma LC, arc: d0, theta | B8 arc, `--d0=1e7` | delta_Phi (delta_ref 200) | (H8)(ii) |
|---|---|---|---|---|
| 40 | closes, 3586305.5, 0.0494 | closes (stored) | 358.117 (stored) | fails (stored) |
| 41 | closes, 3586305.5, 0.0491 | closes, re-verified | 307.065 | fails |
| 42 | closes, 3586305.5, 0.0489 | closes, re-verified | 265.274 | fails |
| 43 | closes, 3586305.5, 0.0486 | closes, re-verified | 231.063 | fails |
| 44 | closes, 3586305.5, 0.0485 | closes, re-verified | 203.055 | fails |

Every Lemma LC row closes after 4 iterations with ratios at most 0.990 and d0 <= 1e7. So the B8 side holds at none of
41 to 44, and the smallest integer ln n0 at which it holds is 45. The forecast scores 25 of 27: every verdict and every
delta_Phi (within 0.003%) is a hit, and theta at 40 and 41 is a miss (0.0494 and 0.0491 against 0.0487 and 0.0486; theta
grows faster than linearly as n0 falls).

| File | What it holds |
|---|---|
| `lcL.log`, `.out`, `lcL_lip.json` (L 40 to 44) | `b8m_lc.py 4 L --outer=arc --rA=2e-6 --rW=2e-6 --lip --lipout=... --log=...` |
| `arcL_d0.jsonl`, `.out` (L 41 to 44) | `b8m_scan.py 4 L --outer=arc --rA=2e-6 --rW=2e-6 --d0=1e7 --log=...` |
| `h8_L_d0.out`, `.err`, `.exit` | `b8m_h8.py 4 L --log=arcL_d0.jsonl --outer=arc --rA=2e-6 --rW=2e-6 --d0=1e7` (exit 1: NOT PROVED) |
| `scan_code.txt`, `scan_times.txt` | the commit and the times of the scan |

## The four code gaps

Branch `wip/i366-lc4045` on main afaa1934, one commit per gap. Each `code.txt` holds the commit a run was made at.

| commit | gap | change |
|---|---|---|
| a4ecbfe4 | 1 | `b8m_lcj.py` and `b8m_lc_numcheck.py` take `--outer` and refuse a record of the other mode; `b8m_lcj.py` refuses arc records and checks u* <= Z_B |
| 7d4900d4 | 2 | `b8m_atoms.centre_zeros`: Lemma F's structural zeros at the centre (bound 1e-50), now run by `b8m_scan.py`, `b8m_h8.py` and `b8m_lc.py` |
| f1cf2bf2 | 3 | `b8m_lc.py`'s maxima compare exact points, not doubles; `review_366/max_check.py` scans `b8m_lc.py` |
| a1da6cfd | 4 | `b8m_bounds.Geo` refuses gamma0 >= 1/2 in arc mode and with the arc region A |

| File | Command | What it holds |
|---|---|---|
| `gap1.sh`, `gap1.log`, `gap1/` | `OLD=<HEAD's two scripts> gap1.sh` | invariance: `lcj.out`, `lcj.json`, `numcheck_n1e3.out` identical to main's `b8m_lcj.log`, `b8m_lcj.json`, `b8m_lc_numcheck_n1e3.log`, and the verdicts of `--mutate=kernel`, `Om` as in `b8m_lcj_mutations.log` (`compare.txt`). Controls: `--mutate=ustar` (u* 0.009 > Z_B 0.0085), `--outer=arc` on `../lc_chain/lc50.log`, and `--mutate=outer` on `mixed_L73.89.log` (`b8m_lc_K4.log`, then an arc record at 73.89) each exit 1, in both scripts where they apply. On the mixed log the fixed scripts pick the full record and reproduce the stored outputs; the old `b8m_lcj.py` picked the arc record and failed its recheck, and the old `b8m_lc_numcheck.py` used the arc record silently. `numcheck_arc_L45.out`: the numerical check of the arc record at 45 passes |
| `gap2.sh`, `gap2.log`, `gap2/` | `OLD=<HEAD's scripts> gap2.sh` | `--mutate=series`: `b8m_scan.py` at 14 (same message as `../followups/F4_mut_series_L14.out`), `b8m_h8.py` at 45 and `b8m_lc.py` at 50 exit 1 on tau_D 15.08. Before the fix `b8m_h8.py` PROVED (H8)(ii) at 45 and `b8m_lc.py` closed at 50 with the mutated series (exit 0) |
| `gap3/` | `review_366/max_check.py [--mutate=float_key_lc|float_key]` | PASS; both mutations FAIL (exit 1). `max_check_old_b8m_lc.out`: run on HEAD's `b8m_lc.py`, it finds its five keyed maxima and fails |
| `gap4.sh`, `gap4.log`, `gap4/` | `OLD=... gap4.sh` | `--gamma0=0.5` in `b8m_scan.py` and `b8m_bounds.py` at 14 and `--gamma=0.5` in `b8m_h8.py` at 45 exit 1 ("gamma0 must be below 1/2"). The old code (`git archive a1da6cfd~1`, `old_code.txt`; `b8m_formal.py` puts its own folder first on sys.path, so a copy of one script imports the new modules) wrote a failed scan record at 14 and stopped `b8m_h8.py` on another bound |
| `inv.sh`, `inv_G2/`, `inv_G3/`, `inv_G4/` (and `.log`) | `inv.sh G2 scan h8 lc`, `inv.sh G3 lc lcj`, `inv.sh G4 scan h8` | after gaps 2, 3 and 4: the scan rows (arc 14, arc 73.89 to 16, full 73.89) against `../arc_review/`, `b8m_h8.py` at 40, 45, 50 against `../lc_chain/`, Lemma LC full at 73.89 and arc at 50 with their matrices against main's `b8m_lc_K4.log`, `b8m_lc_lip.json` and `../followups/F3_lc_arc_L50*`, Lemma J against `b8m_lcj.log`: all IDENTICAL apart from the time fields (`compare.txt`) |

The `OLD` runs of gaps 1 and 2 ran HEAD's copies of the changed scripts, whose imports may resolve to the branch's
modules (`b8m_formal.py` puts `solver/proof` first on sys.path). That is the old code in effect: gap 1 changed only the
two scripts, and gap 2's module change only adds `centre_zeros`. Gap 4 changed a module, so its old runs were made in an archive of a1da6cfd~1;
the first two `old_` lines of `gap4.log` are from the copy and are superseded by its last lines.

The notes: proof/B8_arc_review.md §10 of the main repository (commit 170f7ae0 on the branch) has the write-up and the
proposed text for P7_scope.md, B8_constants.md and B_chain.md. `python3 check_numbers.py --selftest` at 170f7ae0:
3196 of 3196 checks pass, and 3196 of 3196 reject a value shifted by one unit.
