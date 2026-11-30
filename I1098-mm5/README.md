# I1098-mm5: full direct solves for the Delta_inf ladder on the Mac mini M5 Pro (#1098)

Machine: macmini-m5-pro (Apple M5 Pro, 18 cores, 48 GB, macOS 27.2.1), runner `choptuik-mm5-i1088-me2`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1098

- `kfree300/`: D 300's p1 horizon harmonics 15-31 released, to measure the tail that the full system of record (harmonics
  1-13 free) holds at zero.
- **ladder/D20000** (far point D 20000, 2026-11-28 to 11-29; relayed from mm5 by the coordinator, since mm5's clone is
  not committed from): far_point2.sh's start, gate (ks 21000 region), patched M 32 releases h5-h13 (7.3 h), the qd tail
  `tail/` stopped in h13 outer 1, and the Newton-Krylov tail `tail_nk/` (resume_tail_nk.sh, raw 2f96747ee;
  wip/i1117-nk-fastmul7 16166226 on fastmul7-site) through h23 in 9.3 h, then its k* stage (`tail_nk/k/kstar`, gain
  8.904e31, re-converged to |F| 1.15e-64). Final Delta 1.644412438391850587614423322259381020717. Its kmax_rule.py
  cannot be evaluated (h17-h23 released with no steps after the tail patch); a rule for patched tails is still to come.
  The `*_pc.npz` files (24 MB each) are the Newton-Krylov preconditioners.
