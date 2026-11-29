#!/usr/bin/env python3
"""#1119: convert the operand dumps of MD_SERIES_OPS (ops.patch) to npz for #1120.

pairK.bin, little endian:
  u64 x7: len(x), len(y), parts per value NP, o (first output of the pair in the square), n (outputs of the
          square), start_x, start_y (first index of each block in the square's series)
  i32 x4: spread of x's block, spread of y's block, Cfg.spread, Cfg.prec
  i32 x8: s (the slope per lane), frame_x, frame_y (the blocks' largest scaled exponent per lane)
  f64:    x then y, each [len][NP][8 lanes], part 0 the largest
Writes pairK.npz: x, y [len][NP][8] f64; s, frame_x, frame_y [8] int32; start_x, start_y, o, n int64; spread (the
pair's: the larger of the two blocks'), spread_x, spread_y, cfg_spread, prec.
"""
import sys
import numpy as np

for path in sys.argv[1:]:
    raw = open(path, "rb").read()
    h = np.frombuffer(raw, "<u8", 7)
    lx, ly, npart, o, n, sx, sy = (int(v) for v in h)
    off = 56
    sp = np.frombuffer(raw, "<i4", 4, off); off += 16
    sl = np.frombuffer(raw, "<i4", 24, off); off += 96
    body = np.frombuffer(raw, "<f8", offset=off)
    assert body.size == (lx + ly) * npart * 8, (body.size, lx, ly, npart)
    x = body[: lx * npart * 8].reshape(lx, npart, 8)
    y = body[lx * npart * 8 :].reshape(ly, npart, 8)
    out = path[:-4] + ".npz"
    np.savez(out, x=x, y=y, s=sl[:8].copy(), frame_x=sl[8:16].copy(), frame_y=sl[16:].copy(),
             start_x=np.int64(sx), start_y=np.int64(sy), o=np.int64(o), n=np.int64(n),
             spread=np.int32(max(sp[0], sp[1])), spread_x=np.int32(sp[0]), spread_y=np.int32(sp[1]),
             cfg_spread=np.int32(sp[2]), prec=np.int32(sp[3]))
    print(out, "x", x.shape, "y", y.shape, "o", o, "n", n, "start", sx, sy, "spread", sp.tolist())
