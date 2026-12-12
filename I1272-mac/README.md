# I1272-mac: the second S1 zero at M = 3: control, r1 map over (A, w/w_inf), box count and the full solve

Machine: Apple M5 MacBook Air (coordinator). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1272
Code: choptuik-large-d 6811948e6, `solver/inner_stokes/hier.py`, venv-md720. Seed file for the harmonics:
`I82-win2/sigF_w1.10_K45_J1500_p1280.json` of this repository (copied under a `_phys` name so hier.py sums it to A^45).

- m3_control.log: `hier.py 3 2.726 1.0156` (the known zero, control). m3_candidate.log: the full solve from (3.67, 1.0989)
  with the K 45 seeds, stopped by hand after 25 min in one evaluation. run.sh, progress.txt: those two runs.
- grid/: `hier.py 3 A w --fixA` logs (S3 solved, r1 printed): grid_one.sh for w 1.04-1.10, cont_A.sh for w 1.1025-1.20
  by continuation in w from each A's w 1.10 solution. A3.45_w1.10 and A3.85_w1.10 are the re-solves from w 1.08 (the
  seeded ones, with r3 7.6e-3 and 7.2e-2, are in grid_seed_failed/, with the seeded w 1.12-1.16 points whose S3 failed).
- wind.py: the winding of r1's phase per cell and around the box boundary: +1.000 over 104 points, largest step 39 deg.
- m3_zero2.log: the full solve from (3.775, 1.126): ZERO at A 3.770594553, w/w_inf 1.128592497.

## M = 3 radius check and M = 5 (2026-12-12)

- m3_zero2_xi015.log: the M = 3 zero at radius 0.15: A 3.770595534, w/w_inf 1.128593739 (1e-6 from radius 0.2).
- probe_m5*.py: timing of single inner evaluations; the arc at radius 0.2 crawls while B5, C5 are untuned.
- m5/ (`hier_nb.py`, numba backend, venv with numba 0.68.1; main 4757e7d1b and later, solver code unchanged):
  - Failed routes, kept for the record:
    - m5_*.log: hier.py without a B5, C5 start, stalled in single evaluations.
    - m5nb_*.log: hier_nb `--pretune` at 0.15. The known-zero control stopped at (2.724198, 1.008386), |r1| 85, after
      one level-1 step; the second zero rejected every level-1 trial.
    - m5t_*.log: diagnosis. Started at the stored M = 5 zero, it stays within 2e-5; restarted from the control's stop, it
      reaches (2.718583569, 0.999229093).
    - m5p_*.log, loop_m5.sh: `--predict --floor` restarts. The control did not move, so this route fails its control.
    - outer.py, outer_*.log, ctl/ctlflip/z2/z2b.jsonl: damped Newton on (A, w) over fixed-(A, w) solves.
      - Control from the M = 3 zero: ends at (2.718579586, 0.999228986), 4e-7 and 6e-7 from the stored zero.
      - Mutation flipw: does not move, as required.
      - Second zero: r1 is noisy at the 1e4 level, and the finite-difference Jacobian is noise.
  - grid5.py / gridM.py (MM, XI1 environment), bilin.py: r1 on a grid of fixed-(A, w) M = 5 solves by continuation. The
    winding of r1's phase per cell and around the box, and the zero of the bilinear interpolant in a winding cell.
    - gctl (known zero, 0.15, 7x7): box +1; the one winding cell holds the stored zero; sub-box A >= 2.72 counts 0;
      bilinear zero (2.718429, 0.999154). A linear fit over the box misses by 4.6e-3, so it is not used.
    - gctl20 (0.2): same cell, bilinear zero (2.718430, 0.999171).
    - gctl13 (0.13): box +1, but 5 cells wind (+/- pairs, edge steps to 174 deg). Noise; this radius fails its control.
    - gz2 (second zero, 0.15, 14x12, A 3.66-3.79, w 1.095-1.150): box +1, one cell at the box edge, A 3.66-3.67,
      w 1.100-1.105, bilinear (3.661584, 1.102870).
    - gz2f (0.15, 11x11, A 3.635-3.685, w 1.090-1.115): box +1 (largest boundary step 22 deg), one winding cell
      A 3.660-3.665, w 1.1025-1.1050, bilinear (3.661721, 1.102855). r3 1.6e-4 to 1.5e-2, far above #1021's bar of 1e-6.
      At the 15 points the two grids share, r1 differs by 1e3-2e4 (up to 30% of |r1| next to the zero).
    - gz2f20 (0.2) and gz2f13 (0.13): the first solve fails (r3 230 and 14), so no grid.
  - fx/: every fixed-(A, w) solve's log, named by run and evaluation.
- m7/m7_test.log: `hier_nb.py 7 3.661721 1.102855 --fixA` from the M = 5 zero's harmonics, `--pretune --schur --floor`,
  radius 0.15. Floors |r7| 9.3e3, |r5| 9.2e8, |r3| 6.3e13 (r1 7e17): the double-precision floor, so M = 7 is not
  reached. Its harmonics (unsolved) give |F5/F3| 0.081, |F7/F5| 0.081.
