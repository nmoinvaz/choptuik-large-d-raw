# I1112-dh610: case (v) of #1112, R1 re-solved by chord steps onto R2's map, and its refused root

Machine: dh610 (Fedora 45, i7-12700, 20 threads, 62 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1112

The run wrote into `~/Source/i1112` on dh610, outside this repository. The coordinator copied its files here on
2026-11-28 after the run had ended. Script: `i1112_dh610.sh`. Code: wip/i1101-weakdir 0ee1d95d, with the Rust block 12.

- R1 is the k_c 127, D 23.0, κ 0.5 state (pins 0124dbd2, 944a8179). It got a fresh Jacobian and SVD (`jac.log`,
  `svd.log`).
- It was then re-solved by chord steps onto R2's 8351-step map at κ 0.35 (`chord_0.35.log`, |F| 3.13e-10). The control
  used an 8595-step map at κ 0.34 (`chord_0.34.log`, |F| 3.12e-10).
- `root.log`, `root_v.jsonl`: the root on [0.110, 0.135] around R2's 0.117824909 was refused. The hybrid det M sign is
  −1 at both ends, robust at both, and the det-linear estimate is 0.137.
- `root2.log`, `root_v2.jsonl`: the root on [0.08, 0.17] was refused the same way. The sign is −1 at both ends and the
  det-linear estimate is 0.170.

Not here, because each file is over 90 MB. Both are still on dh610 in `~/Source/i1112`:

| file | size | sha256 |
|---|---|---|
| jac_r1.npz | 526 MB | f10f5af873bc13acb30dc8d7e8c1f73a91808bca68243e5a6b21caea61f55c1c |
| svd_r1.npz | 1.1 GB | 5ab6316ed2ed0ff12f9a7717787c93fea3d87cecaaac18d0e7124cb70fdf1743 |
