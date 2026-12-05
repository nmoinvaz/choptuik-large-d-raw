# I1146-mm5: D 50000 harmonic 19, the pending step taken

Machine: mm5 (macmini-m5-pro). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1146

h19fix/: release_ls h23 rerun from the released h23 state of I1098-mm5/ladder/D50000/tail with --ddelta 1e-30, so that h19 pending step (dDelta -4.11e-26) is taken; the far point own code (choptuik-nk/hp 16166226), kernel (site_A_d50k) and flags otherwise. Script and log: run.sh, run.log.

h19fix2/: the same rerun to its end (run.sh, run.log; 2026-12-03 22:13 to 2026-12-05 02:19 UTC, ended by its 12 h `timeout`,
rc 124, after the h23 stage had written its state). h19 took the pending step (Delta -4.1075e-26) and released at outer 1
(next step's dDelta -1.1e-38, target |F| 1.48e-66). h21 and h23 each stopped at a Delta floor (pending 2.2e-28, 1.2e-27)
and raised the target |F| to 1.09e-56 and 5.61e-49 while moving Delta by under 1e-35: release_ls_h19_D50000.0000.npz is
the best state. The *_pc.npz files are the NK preconditioners (24 MB each).
