# I1111-mac-s2: an l = 1 root without the near-solution ladder, k_c 31 and k_c 55 checks (#1111 stage 2)

Machine: Nathan's Mac (the coordinator's machine, shared with other projects; load 40 to 100 during these runs), Mac research subagent of t5.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1111 (stage 2). Written 2026-11-28 16:22 UTC. The k_c 55 double-double runs had started but had not finished. Their bars are below.

Code: branch `wip/i1111-stage2` of choptuik-large-d (from `wip/i1101-weakdir` 0ee1d95d), `solver/matter/ell_orth.py`. Its docstring gives the method, the commands and the planted cases. Venv `~/venv-1025dd` (Python 3.14, numpy 2.5.4, scipy 1.18.1, multidouble). Run from `solver/matter`, nice 10, 1 or 2 BLAS threads.

## Inputs (raw main, blobs by `git hash-object --no-filters`)

| name | file | blob | record / map | blob |
|---|---|---|---|---|
| k_c 31, D 10.5 | I1025-mac/out/sol_l1kc31r1025_D10.5000.npy | f07a8984 | l1kc31r1025.jsonl | e5a87ec5 |
| K35 (k_c 55, D 16) | I1101-mac-weakdir/B/sol_l1kc55k035m_D16.0000.npy | 9a05efa5 | B/l1kc55k035m.jsonl | 9dfe0d9f |
| chord-all (k_c 55, D 16) | I1101-mac-weakdir/B/seg/sol_all_D16.0000.npy | 5bd737d7 | sol_all_D16.0000.map.json | 5d50f371 |
| K35 + 1e-11 along the inner part of (chord-all − K35) | in/sol_k35plant_D16.0000.npy (this folder, made by `ell_orth.py plant`, nodes 1–3, fields p, m, ψ) | 705b93df | in/sol_k35plant_D16.0000.jsonl | 1d83c17b |
| R2 (k_c 127, D 23) | I1101-dh170/in/sol_l1kc127k035w2_D23.0000.npy | 25ba3a91 | l1kc127k035w2.jsonl | 9111bfca |
| chord035 (k_c 127, D 23) | I1110-macm3/sol_chord035_D23.0000.npy | 205b6a90 | sol_chord035_D23.0000.map.json | 3bed6d4d |

## Bars

Revised at 16:31 UTC, before any double-double k_c 55 root existed. The runs started at 16:15 used the earlier
method and were stopped before they reached a root. On the float64 grid the earlier method (residual-floored
combinations of decaying directions, floor 1e-7) moved its root by up to 1e-2 with λ_ref, because a combination
weighted by 1/s turns quickly with λ. It was replaced by the tail drop of whole directions (`ell_orth.py` b9d7b880,
docstring), and the floor went from 1e-7 to 3e-5, inside the float64 gap of ρ_max (1e-6.0 to 7.9e-4 at k_c 55).
The bars below are the revised ones.

1. `ell_orth.py selftest` exits 0. Each of `--mutate=keepall`, `--mutate=cutplus` and `--mutate=lref` exits 1.
2. k_c 31, D 10.5: the `ell_orth` root (double-double block 12, floor 3e-5) lies within 1e-8 of `d18_secant.py run`'s
   hybrid det M root. At this state ρ_max ≥ 1.3e-2, so nothing is dropped and the bar compares two determinant codes
   (QR sweep against dd_logdet LU). Control: floor 0.2 drops all 31 decaying directions and must move the root by
   more than 1e-8.
3. k_c 55, D 16, at floor 3e-5 and λ_ref the bracket's low end: |root(K35) − root(chord-all)| ≤ 1e-5. Control: with
   floor 0 (det M) the two differ by more than 1e-5, or one has no root in the bracket. Also reported: floors 1e-5
   and 1e-4 (inside the gap), 1e-6 and 1e-7 (inside the near-solution band), and λ_ref at the high end and at
   2.2450. The spreads over λ_ref and over floors inside the gap are the method's systematic and are not judged by
   this bar.
4. k_c 55, D 16, plant: |root(K35 + plant) − root(K35)| ≤ 1e-6 at floor 3e-5 (the issue's stage-2 planted control).
   Control: det M's root (floor 0) moves by more than 1e-6, or leaves the bracket.
5. Interpolated blocks: the check of `--interp` stays within 1e-12 of a direct block at one extra λ. If it does
   not, the run refuses.
