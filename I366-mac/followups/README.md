# I366-mac/followups: B8 arc-mode review follow-ups F3 to F7 (controls, invariance reruns, Lemma LC in arc mode)

Machine: Nathan's MacBook Air (Apple M5), macOS 27.0.1. Python 3.14.7, python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0,
jq 1.8.1. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366. Review note: `proof/B8_arc_review.md` of the
main repository, section 10. Branch `fix/i366-followups`, one commit per finding. The runs were made at the commits
below, on main 648e2cd6. The branch was then rebased onto main c8a05894, with SOFTWARE.md's count
folded into F5; `git diff` of `solver/proof` between each run commit and its rebased commit is empty.

| run commit | rebased | finding | change |
|---|---|---|---|
| b16db532 | 5f86d444 | F4 | `b8m_scan.py` checks Lemma F's structural zeros at the box centre (bound 1e-50) |
| be1cadb3 | c9b65fd1 | F5 | exact maxima in `b8_alg.bsup` and `b8m_bounds.improve`; `review_366/max_check.py` |
| bead558f | faa19103 | F6 | `kernel_consts` refuses a non-finite cell; `--mutate=nan` |
| 9e0b863f | 8a7b8332 | F7 | `Geo` refuses an unknown `outer` and, in arc mode, n_0^gamma0 <= x_F |
| d88bff74 | 47b5f855 | F3 | `b8m_lc.py --outer=arc [--gamma0=0.3]` |

Commands from the main repository's `solver/proof` (`ARC` = `--outer=arc --rA=2e-6 --rW=2e-6`), at nice 10, at most
two processes at a time.

| File | Command | What it holds |
|---|---|---|
| `invariance.sh` | `invariance.sh <tag>` | the three stored rerun sets and their comparison with `../arc_review/` by jq, dropping only `time` |
| `inv_F4/` to `inv_F7/`, `inv_F3/` (and `.log`) | `invariance.sh F4` etc., after each commit | `L14.jsonl` (`b8m_scan.py 4 14 ARC`), `rows.jsonl` (`4 73.89,60,50,40,30,20,16 ARC`), `full_L73.89.jsonl` (`4 73.89 --rA=2e-6 --rW=2e-6`), `code.txt` (the commit), `compare.txt`: all IDENTICAL to `base_L14`, `base_rows`, `unmut_full_L73.89` |
| `F4_mut_series_L14.out` | `b8m_scan.py 4 14 ARC --mutate=series` | control of F4: exits 1, tau_D 15.08, tau_b 11.66, tau_v 0.0797 at the centre (no record) |
| `F5_max_check.out` | `review_366/max_check.py [--mutate=float_key]` | F5's check: PASS; its control: FAIL, exit 1 |
| `F6_mut_nan_L14_nocheck.jsonl`, `.out` | `b8m_scan.py 4 14 ARC --mutate=nan`, with the mutation but before the finiteness check | the NaN cell dropped silently: the record equals `base_L14` apart from time |
| `F6_mut_nan_L14.jsonl`, `.out` | the same after bead558f | control of F6: `fail: kernel cell not finite`, no closure |
| `F6_nan_probe_L14.out` | `review_366/nan_probe.py --log=../arc_review/arc_rows_K4.jsonl --L0=14 [--mutate=nan]` | the review's probe: 0 non-finite balls (exit 0); with its NaN, `kernel_consts` raises (exit 1) |
| `F7_controls.out` | `b8m_scan.py 4 14 --outer=Arc ...`, `b8m_scan.py 4 13.75 ARC --gamma0=0.2` | controls of F7: both exit 1 |
| `F3_lc_arc_L50.log`, `.out`, `F3_lc_arc_L50_lip.json` | `b8m_lc.py 4 50 ARC --lip --log=... --lipout=...` | Lemma LC in arc mode at ln n0 = 50: closes (ratios <= 0.990), d0 = 3.586e6, theta = 0.0479, 84.9 s |
| `F3_lc_full_L73.89.log`, `.out`, `F3_lc_full_L73.89_lip.json`, `F3_lc_full_compare.out` | `b8m_lc.py 4 73.89 --rA=2e-6 --rW=2e-6 --lip ...` after d88bff74 | full mode unchanged: record and matrix identical to main's `b8m_lc_K4.log` and `b8m_lc_lip.json` (time fields dropped) |
| `F3_lc_bands_compare.out` | jq on `F3_lc_full_L73.89.log` and `F3_lc_arc_L50.log` | LC's constants per band in the two modes: N0, Na and L agree to 2.2e-6 or better, and d0 and its rho4 part are the same |
| `F3_kernel_compare.out` | jq on `F3_lc_arc_L50.log` and `inv_F3/rows.jsonl` | LC's far-region kernel in arc mode equals the B8 arc row's at 50; the control row 40 differs |
| `F3_lc_guards.out` | `b8m_lc.py 4 50 --outer=Arc`, `4 50 --outer=arc --gamma0=0.5`, `4 9 --outer=arc` | controls of the arc guards: each exits 1 |
| `F3_code.txt`, `F3_start.txt` | | the commit and the start time of the F3 runs |

The comparison of `invariance.sh` can fail (`invariance_control.out`): the stored `mut_series_L14.jsonl` against
`base_L14.jsonl`, and a record with h_S moved by one ulp (93811440.59099732 to ...734), both compare as different.
