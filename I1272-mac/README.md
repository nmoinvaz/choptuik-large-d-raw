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
