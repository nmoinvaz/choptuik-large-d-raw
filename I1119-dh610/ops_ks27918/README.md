# I1119-dh610/ops_ks27918: the operands of two block pairs past 2^13 terms, D 50000 state at ks 27918 (#1119, for #1120)

The first two block pairs with la + lb - 1 > 8192 that `series::mullow_pairs` reached in one octo-double residual of
the D 50000 state (`I1098-dh610/ladder/D50000/jump/start_kc260.npz`) at ks 27918, with `HP_HORIZON_RELAXED=1`, 4
threads, kc 260. hp at c21ba40d on multidouble's 5.1.0 lineage (09f1118 plus the tiling commit, then the profile
counters and `ops.patch`, which write the operands of the first two such pairs when `MD_SERIES_OPS=DIR` is set).

| file | block terms (x, y) | la + lb - 1 | start x, y | o | n | spread x, y | cfg spread | prec |
|---|---|---|---|---|---|---|---|---|
| `pair0.npz` | 5792, 5792 | 11583 | 0, 0 | 0 | 11535 | 128, 128 | 32 | 424 |
| `pair1.npz` | 5879, 5879 | 11757 | 0, 0 | 0 | 11535 | 128, 128 | 32 | 424 |

- They are the operand blocks of side-8192 squares (see `../README.md`: one pair of blocks of up to 5800 terms each
  per square). The two pairs have different data (`x` and `y` differ on their common prefix) and different lengths.
  The longest pair of this state, by the profile, has la + lb - 1 = 11839.
- `x`, `y`: float64 `[terms][8 parts][8 lanes]`. A value is the sum of its 8 parts (octo-double), part 0 the largest,
  per lane; the 8 lanes are 8 independent products. No part 0 of `x` or `y` is zero, and all values are
  finite. `frame_x`, `frame_y` `[8]` int32: the block's largest exponent per lane (the scaling frame); `s` `[8]`: the
  slope per lane; `spread*`: the block's exponent range after scaling in bits; `cfg_spread`, `prec`: `Cfg`'s.
- `start_x`, `start_y`: the block's first index in the square's series; `o`, `n`: the pair's first output and the
  square's output count as the hook wrote them. The full convolution of the two blocks has la + lb - 1 terms.
- `ops_to_npz.py` converts the hook's `pairK.bin` (format in its docstring) to these files. `test_ops_to_npz.py` checks it
  on a planted pair and fails on a corrupted one (its control). `ops.patch` is the hook; it applies on top of the
  profile counters (`prof2.patch`, added to `I1119-dh610/` with the timing runs).
