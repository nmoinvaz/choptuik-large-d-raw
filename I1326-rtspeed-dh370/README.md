# I1326-rtspeed-dh370: times and checks of the RT shooting solver's f64 Jacobian, D 3.05 at 48 to 192 points

Machine: dh370 (Intel i7-8700, 12 threads, shared; the runs use 4 threads at nice 10), Fedora, rustc 1.100.1.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1328

The program is `solver/rt/shoot` of branch wip/rt-speed. Folders by build:

| folder | source | what |
|---|---|---|
| base | the solver before the speed work | bench48, bench96 |
| new | cb6f9110f for walk*, real1 and large1; earlier commits for the rest | kept factors (walk48a, walk48b, walk96a, real1), M 128 and 192 from the M 96 state (large1), fewer orders (jk1), the bench by matrix product (mat48, mat96) |
| new3 | ae2ba0698 with a lane switch and a timing line added | the floor rule and its control (floor1), lanes (lanes1), products at M 192 (fft1), controls, D 4, 6, 10 and quad-double (checks1) |
| new4 | 3d43e06d0 | every size from the M 48 solution (table), nodes (nodes), quick against release (profiles), end against inner nodes (inner) |
| new5 | 1a6fda30a | placed nodes and the constraint's bar on real solves (rule), lane pairs (lanes2), D 3.002 at M 192 (low192), the false root of D 3.43 at M 64, 96, 128 (false) |

Results of the last runs (new5, 4 threads; Delta differences from the states' two parts):

| log | run | result |
|---|---|---|
| rule | M 64 raised to 96 at D 3.3, nodes kept (0.1 to 0.8) | not solved, 2 Jacobians, 26.4 s (build new4) |
| rule | the same, nodes placed (0.052 to 0.896) | solved, 1 Jacobian, 19.0 s |
| rule | M 192 at D 3.05 from the M 48 solution, nodes placed | solved, 1 Jacobian, 211.8 s, 653 MB, constraint 1.9e-27 |
| lanes2 | M 128, --lanes=4 against 8, three runs each | 54.7 against 64.4 s (means), -15.0% |
| lanes2 | M 192, one pair | 181.7 against 233.1 s; rule's run with 4 took 211.8 s, so -9% to -22% |
| low192 | D 3.002 at M 192 from M 128 | solved, 355.3 s; Delta of M 128 minus M 192 -1.1e-28, below the residual 1.4e-27; constraint 2.9e-12 to 2.7e-20, top quarter of harmonics 2.5e-13 to 2.6e-19 |
| false | the false root of D 3.43 at M 64, 96, 128 | constraint 0.23 at all three, top quarter 7.5e-7, 1.2e-9, 2.1e-12; Delta settles (differences 2.3e-13, 2.0e-21) |

`scripts/` holds the scripts that made the logs, `states/` the solved states (s48_3.05 is the M 48 start; j192s is D 3.002 at M 192; fs96 and
fs128 are the false root). In the logs `rc` under GNU
time's line is the program's exit code from new3's logs on; in `new/` it is time's `%x`, which prints 0 for a run that
was ended by a signal. Runs without a result were ended by hand or by their time limit (rc 124 in new4 and new5): in
new4/inner.txt M 192 with the bad end nodes stopped at 600 s.
