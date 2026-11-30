# I1129-mac: factored form S in hp (centre series to the join, Moebius A_0 horizon), checks and planted truth

Machine: the coordinator's Mac (Apple silicon, macOS 27), session t5d.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1129

Code: branch `wip/i1129-factored` of choptuik-large-d (`hp/factored_check.py`, `hp/factored_solve.py`), hpkernel
built from that branch (multidouble release/5.1, multishoot 4.1.0). Each log names the kernel's path and crates.

States read (all from this repository):
- `I1098-mm5/ladder/D20000/tail_nk/k/kstar/release_ls_h15_D20000.0000.npz` (D 2e4, kstar 15, bound_after 6.136e-20)
- `I1098-mac-a/ladder_records/D1000/release_ls_h31_D1000.0000.npz` (D 1e3)

Files are listed below as they are added.

## Criteria, written before the runs (2026-11-30 10:18 UTC)

- `factored_check.py` (step 1): mpmath's rows E1, E3, E4, E5 at 0.25, 0.5, 0.75 x_l at most 1e-70 of their largest
  term; mpmath's truncation (order kc against kc + 40) at most 1e-62; the kernel's centre series and A_0 at x_l
  against mpmath at most 1e-60. Controls that must FAIL: double-double 2 pi, FS_MUT_FLUX, `--mutate=e4`.
- `factored_solve.py` (step 2, planted truth at D 2e4): from the state with Delta moved by 1e-10, the factored
  octo-double Newton stops converged or at its floor, its own bound gain max |F| is at most 6.136e-22, and
  |Delta - Delta_ref| <= 6.136e-20 (kstar.json's bound_after). Run at kc 120 and 160 and the join at x 0.7068 and
  0.6, with kfreeze 15 and freeze_m 0 (hp's rows); freeze_m 1 (m_h's harmonics above 15 pinned) is run and judged by
  the same criterion. Control: `--mutate=flux` must FAIL.
- Planted truth at D 1e3 (added 10:22 UTC, before any run): the same criterion with budget 4.7e-26 (delta_all.csv's
  err for D 1000, "ladder err_sum (bound to k*, estimator past it, cross-checks)": not a rigorous bound), kfreeze 31,
  kc 240 and 280, join at x 0.7.
- The cost per residual against D is recorded from each run's own timing (no matrix of runs).
