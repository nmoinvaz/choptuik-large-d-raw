# kstar_stage.sh v2: the k* re-converge on a patched tail

`tools/kstar_stage.sh` v1 re-converged the k* system by `release_ls --harm 15 --kmax 15`, which holds p1's harmonics
above 15 at zero. On a tail from an M 32 h13 state those harmonics are zero at h15's release, so that was the tail's own
system: at D 622, 747, 896, 2000, 2231, 3214, 4628, 5555 and 8000 the re-converge started at exactly the |F| at which the
tail released h15. On a patched tail (patch_held2.py writes harmonics 13-21) they hold the fitted values, and
`--kmax 15` zeroed them. D 20000's k* stage (I1098-mm5/ladder/D20000/tail_nk/k/kstar) started at |F| 2.412e-12
against the tail's 3.623e-58 and moved Delta by +6.136e-20. That is the truncation of h17..h21, -(c17 + c19 + c21):
c17 runs -8.68e-20, -8.05e-20, -7.38e-20, -6.60e-20 at D 2231, 2828, 4000, 8000. It is not an error of D 20000's
solution, and its kstar.json is not used.

v2 (blob 1c403787) re-converges with `--kmax KM`, KM the final state's harmonic, so harmonics 17..KM stay at the h15
state's values: the tail's own system, on both kinds of tail. A guard then compares the re-converge's first |F| with the
tail's release |F| and stops with exit 6 (kstar.json keeps the bound before) when it is more than 100x larger. On the
stored logs the guard fires at D 20000 and passes at the nine points above (`guard_check.log`).

The canonical far_point2.sh, far_point3.sh, resume_tail_nk.sh and d10000_a_170.sh pin v2's blob. The far points
running on 2026-11-30 (D 10000 on dh170, D 32000 on dh610, D 50000 on mm5) checked v1's blob at their start; v2 is put
into their own tools folders before their k* stages, so a restart of those drivers fails their blob check and needs
a v2 driver.
