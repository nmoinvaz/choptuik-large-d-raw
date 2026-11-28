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
