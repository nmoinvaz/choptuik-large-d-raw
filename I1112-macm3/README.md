# I1112-macm3: R0 re-solved by chord steps on its own map and on R1's map, k_c 127, D 23.0 (#1112 cases (i) and (ii))

Machine: macm3 (MacBook Air M3, 8 threads, 24 GB), runner t5-macm3, account claude-me2. Written 2026-11-28 16:12 UTC, before the runs.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1112 (its body is the record). Order: the coordinator's hc task (2026-11-28 16:11 UTC).
Git over SSH and gh do not work on this Mac: code and raw by anonymous HTTPS, nothing pushed, no gh; the coordinator pushes and posts from the bundle and the post files.

Code: worktree ~/Source/choptuik-ell1fast at 0ee1d95d (wip/i1101-weakdir; from 693a4d79 it differs only in i1101_weakdir.py's detparts command), from solver/matter. Venv ~/Source/venv-macm3-1058b (ellrs neon accelerate); D18_DIR=$HOME/Source/choptuik-ell1fast/solver/matter.
Inputs (raw main 8368ee5c2, blobs checked): R0 = I1101-dh170/in/sol_l1kc127k070w2_D23.0000.npy (90d3e655) and l1kc127k070w2.jsonl (d1a3a641; 4179 steps at kappa 0.7).
SVD: ~/Source/I1110-macm3-local/svd_r0.npz (R0's SVD from #1110, kept local, 1100979486 bytes).

## Question (#1112)
How large is the root scatter between converged states of one system, and where does it come from? (i) a chord re-solve onto the state's own map changes nothing but the strong band's final iterations:
if its root moves by >= 1e-3 the strong band is not fixed at |F| about 3e-10 and the solver's own convergence is the source. (ii) a chord re-solve onto another state's map (R1's kappa 0.5, 5847 steps) is a second instance of #1110.

## Commands (from solver/matter; chords with OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; run_chords.sh)
1. python i1101_weakdir.py chord svd_r0.npz REC STATE 23.0 kappa=0.7  sol_self07_D23.0000.npy      (i)
2. python i1101_weakdir.py chord svd_r0.npz REC STATE 23.0 kappa=0.69 sol_self069_D23.0000.npy     (control for (i): a count other than 4179)
3. python i1101_weakdir.py chord svd_r0.npz REC STATE 23.0 kappa=0.5  sol_chord05_D23.0000.npy     (ii)
4. python i1101_weakdir.py chord svd_r0.npz REC STATE 23.0 kappa=0.49 sol_chord049_D23.0000.npy    (control for (ii): a count other than 5847)
Then both roots at once (run_root.sh), RAYON_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1, 14400 s cap:
5. python i1101_weakdir.py root sol_self07_D23.0000.npy 0.040 0.052 root_self07.jsonl --tol=1e-6 --b12=rust --b12_threads=2
6. python i1101_weakdir.py root sol_chord05_D23.0000.npy 0.085 0.105 root_chord05.jsonl --tol=1e-6 --b12=rust --b12_threads=2
(each bracket widened once by 2x about its centre if it does not bracket, and said so).

## Bars (#1112's acceptance, written before the runs)
1. Each chord state's .map.json has its target map's step count exactly ((i) 4179, (ii) 5847) and |F| <= 5e-10; otherwise stop that case.
2. A control map (kappa 0.01 off) gives another count (0.69: not 4179; 0.49: not 5847); otherwise the count cannot tell maps apart.
3. Reading: delta = root - 0.0455917 for (i) and root - 0.09500769 for (ii) (R1's root).
   (i): |delta| <= 1e-5: chord steps on one map are idempotent, the scatter is the map change's; >= 1e-3: the solver's strong-band convergence itself scatters the root; between: reported as is.
   (ii): |delta| against #1110's +9.8e-3 (delta of the chord state on R2's map); three or more such deltas give the scatter's size.

## Log
- 2026-11-28 16:12 UTC: README written before the runs.
- 2026-11-28 16:12:02-16:12:42 UTC steps 1 to 4 (run_chords.sh, exits_chords.txt, chord_*.log; 10 s each, all exit 0). Bar 1 PASS: (i) sol_self07 4179 steps, |F| 3.1934e-10; (ii) sol_chord05 5847 steps, |F| 3.1381e-10.
  Bar 2 PASS (both controls fired): kappa 0.69 gives 4237 steps (not 4179), kappa 0.49 gives 5967 (not 5847).
- 2026-11-28 16:12 UTC steps 5 and 6 launched at once (run_root.sh via common/launch_1070.py): root_self07 (0.040, 0.052) and root_chord05 (0.085, 0.105); outputs root_*.jsonl, root_*.out, root_*.exit.
- 2026-11-28 16:12:55-17:14:49 UTC steps 5 and 6 ended, both exit 4 (nonrobust last point): root_self07 (8 evaluations, 3034 s) det-linear 0.04612248322132555, robust bracket [0.04612125245611333, 0.046206780484188144]; delta (i) = +5.3078e-4.
  root_chord05 (8 evaluations, 3705 s) det-linear 0.09694932365529696, robust bracket [0.09682609694349664, 0.09698617437624059]; delta (ii) = +1.9416e-3 (R1's 0.09500769). Brackets held, nothing widened.
- 2026-11-28 17:15 UTC extra (not in the order): run_coords.sh = coords of the four chord states against R0 in R0's SVD bands (coords_r0.log): self07 |dz| 8.07e-13, all strong band. post_1112.md built by make_post_1112.py (--selftest passes, --mutate=swap fails).
