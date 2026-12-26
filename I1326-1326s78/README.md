# I1326-1326s78: the seventh echoing solution on a grid by the series route (nodes D 56 to infinity, march to D 40), solution 8's start states, walks and logs
Machine: dh610-fedora
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Task 1326s78. Code: choptuik-large-d branch wip/i1326-s78-grid (hp/ladder_reduce.py, hp/ladder_start.py, hp/s78_walk.py).
Solutions 7 and 8 at M 32 to 64 from the index start of hp/ladder_start.py. `a74/` holds the D 74 starts, `walk7/` and `walk8/` the walks.

2026-12-26 (series route, solution 7): `ser7/` holds the logs and scripts of the run (`m7e.log`, `march7c.log`, ...) and, per folder, states (npz) and rows:
`m7c/` the nodes of 7 at M 41 and 49, J 210, a 0.03 (`rows.csv`, `rows49.csv`), `march7/` the march from D 49.55 to D 40, `n7ref/` the 17 normalized
states of 7 from D inf to 50 (M 17, J 130), `fold7/` the M 25 and M 33 fold test, `restep/` the re-step of 38 finished states with the e6704cab8 build.
`for_s8/` holds the states handed to solution 8 on dh170, with its README. Solver builds: FASTSTOP (-DFL=4 -DIL=2) and FAST35 (-DFL=5 -DIL=3).
