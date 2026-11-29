# I1116-macm3: l = 1 eigenvalues by global Chebyshev-Fourier collocation, k_c 31 and k_c 55 runs (#1116)

Machine: macm3 (MacBook Air M3, 24 GB), 3 BLAS threads, nice 10, a wall cap per run (perl alarm). Subagent of t5.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1116

Code: branch `wip/i1116-coll` of choptuik-large-d, `solver/matter/ell_coll.py` (method, commands and planted cases
in its docstring); design and bars in `matter/ELL_COLL.md` (section 5, written before any real-state run). The commit
of each folder is in its `commit.txt` or log header. Venv `~/Source/venv-macm3-314` (numpy 2.5.4, scipy 1.18.1).

## Inputs (raw main, blobs by `git hash-object --no-filters`)

| name | file | blob | record or map | blob |
|---|---|---|---|---|
| k_c 31, D 10.5 (kappa 0.7) | I1025-mac/out/sol_l1kc31r1025_D10.5000.npy | f07a8984 | I1025-mac/out/l1kc31r1025.jsonl | e5a87ec5 |
| K35 (k_c 55, D 16, kappa 0.35) | I1101-mac-weakdir/B/sol_l1kc55k035m_D16.0000.npy | 9a05efa5 | B/l1kc55k035m.jsonl | 9dfe0d9f |
| chord-all (k_c 55, D 16, K35's map) | I1101-mac-weakdir/B/seg/sol_all_D16.0000.npy | 5bd737d7 | sol_all_D16.0000.map.json | 5d50f371 |

## Bars (copied from matter/ELL_COLL.md section 5)

- k_c 31: lambda_1 converges in N_x, two resolutions 1.5x apart within 1e-9. The difference from the shooting root of
  the same state, 2.873007316352 (kappa 0.7), is reported.
- k_c 55: lambda_1 converges in N_x to 1e-9. Against the kappa-extrapolated shooting value r_0 = 2.24494752: PASS if
  |lambda_1 - r_0| <= |root(K35) - r_0| = 2.0e-6. Two states: |lambda_1(K35) - lambda_1(chord-all)| <= 1e-8 (det M's
  roots differ by >= 3.4e-3, ell_orth's by 6.6e-10).
- The translation mode (lam = 0) is reported, not judged.

## Folders

- `kc31/`: `eig` on the state's background, (E, P) from (8, 10) to (32, 12) and two (u_L, K) variations
  (`kc31_series.sh`, records `kc31.jsonl`, one log per run).
- `kc31r/`: `resolve`, Newton on this discretization's own background from the state, then the eigenvalues
  (`chain1.sh`; records `kc31r.jsonl`; the re-solved backgrounds `bg_*.npy`, layout of `Coll.bg_vector` plus Delta).
- `kc55/`: `eig` on K35's and chord-all's backgrounds (`kc55_series.sh`, records `kc55.jsonl`).

## Folders added after the first two (2026-11-28 22:5x to 2026-11-29 02:2x UTC)

- `kc55/`: also the condensed runs at u_L 0.08 to 769 points for both states and sigma 0.4 (`chain1c.sh`).
  lambda_1 drifts with N_x (2.2448814 to 2.2449536) and the known modes do not appear at sigma 0.4: the horizon
  element is too weak at u_L 0.08.
- `kc55d/`: diagnostics on K35 and chord-all (`chain2.sh`, `chain2c.sh`, `chain2e.sh`): u_L 0.06 to 0.12 at
  385 points; u_L 0.10 at 385, 577, 673 and 769 points with both states; a second shift at 769 points; P 16 at 769
  points (E 48; the progress post of 02:01 UTC called it 785 points, which was wrong). Eigenvectors in `*_vec.npz`
  (`ell_coll.py profile`). The plateau at u_L 0.10 over 385-577 points is 2.24494734 +- 3e-8 (both states);
  beyond it lambda_1 rises by up to 6.5e-7 at 769 points, deterministically (8.3e-11 between shifts).
- `kc55z/`: the zeta-mapped horizon element on K35's background, U 0.10 to 0.18 (`chain2d.sh`, stopped during U
  0.22 by hand, its "zeta done" marker written by hand): lambda_1 moves by about the junction mismatch over U^4.7.
- `psmin/`: sigma_min / sigma_max of the reduced problem at real z, k_c 55 (u_L 0.10, 385 points) and k_c 31 (289
  points).
- `kc55r/`: K35 re-solved in this discretization (`chain2f.sh`): Newton diverged from its first step (Delta +0.057);
  the remaining re-solves (`chain2f.sh`'s second run, `chain2g.sh`) were withdrawn as moot.

The results and their reading are in `matter/ELL_COLL.md` section 7 (branch `wip/i1116-coll`, ad8182d0).
