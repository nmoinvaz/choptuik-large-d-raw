# I366-mac: lever estimates for Theorem B(1)'s threshold ln n0 (double precision, numerical evidence)

Machine: MacBook Air (Apple M5), macOS 27.0.1. Python 3.14.7, numpy 2.5.4, mpmath 1.3.0, python-flint 0.9.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366

Nothing here is a bound or a certificate. The scripts are in the main repository's `solver/proof/`, and the results are
written up in `notes/P7_scope.md` 4.4.

| File | What it holds |
|---|---|
| `n0_levers_repro.log` | `n0_levers.py`: the term-by-term reproduction of ln n0 = 89.75, and its three controls (`--mutate=xphi`, `ustar`, `minbd`) with their exit codes |
| `n0_inner_check.log`, `n0_inner_check_mut_sign.log` | `n0_inner.py check`: Y_in against the series, Z1 against the exact model at n = 1e8, the label distortion against `b5_label_check.log`, the real-axis Y_in; and its control |
| `inner_numeric.json`, `.log`; `inner_numeric_b.json`, `.log` | `n0_inner.py --z0=1e-3 --z2`: Y_in, Z1, Z2's forced part and the label distortion r at each u* |
| `inner_z0.json`, `.log`; `inner_z0_z2.json`, `.log` | `n0_inner.py --z0=2e-3` (and with `--z2` at u* = 0.0081, 0.04): the same quantities from another start point, the spread quoted |
| `inner_label.log` | `n0_inner.py label`: the direct label of Z1 and Z2 against the chain's bound of it |
| `levers.json`, `levers.log` | `n0_levers.py levers`: the lever table, and its control `--mutate=lever_ustar` |

The logs name commits of the branch `wip/i366-levers` before one commit title was reworded. The trees are the same:
d12834c6 is 2eb0c8f8 and 46d0e518 is b0275b89 after the reword; 2f713cd2 is unchanged.

## arc_scan: B8 in arc mode (2026-12-18)

`b8m_scan.py 4 ... --outer=arc --rA=2e-6 --rW=2e-6` from solver/proof (main 4bc8d4db plus the record fix, committed
after as "proof: let b8m_scan.py record runs made with --outer"), python-flint 0.9.0. `PLAN.md` holds the reading,
written before the runs. `try1/` holds the first attempt, which crashed before any record (the key outer was passed
twice).

- `ctl_full_7389.*`, `ctl_full_58.*`: the controls, full mode at 73.89 (closes) and 58 (fails), as stored.
- `arc_K4.*`: the registered grid. B8 closes in arc mode from ln n0 = 14 up and fails from 13 down, every time on the
  c lower bound. Verdict HIGHER (the prediction was 11.63).
- `arc_K4_fine.*`: 13.25, 13.5, 13.75, added after the registered runs. All three fail, so the threshold lies in
  (13.75, 14].
- `run.log`: each command's exit code and time.

## arc_review: independent review of arc_scan (2026-12-21)

The runs, mutation controls and second computations of the review note `proof/B8_arc_review.md` (branch
`review/i366-arc`). `arc_review/README.md` lists every file and its command.
- `h8_sharp/`: (H8)(ii) from #1061's bootstrap h in arc mode (not re-verified by the certificate map) and a rerun of the arc rows 50 and 40.

## followups: the arc review's follow-ups F3 to F7 (2026-12-21)

`followups/README.md` lists every file: the controls of F4 to F7, the invariance reruns after each commit (all
identical to `arc_review/`), and Lemma LC in arc mode at ln n0 = 50 (closes, d0 = 3.586e6).
- `lc_chain/`: B8 and (H8)(ii) in arc mode with d0 = 1e7 at ln n0 50, 45, 40, and Lemma LC in arc mode at 45 and 50.
