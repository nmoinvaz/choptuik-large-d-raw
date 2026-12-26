"""pieces.py SRC A.npz: every ray step that takes c from a piece of an end series, against that piece's validity.
A piece of half width w about xc holds to |x - xc| <= w * reach; a step ending farther is outside it."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/solver/rt")
import rt_shoot_map as R

seen, last = [], {}
piece, about, ray = R.Map.piece, R.Map.c_about, R.Map.ray


def c_about(self, x0, s, inward):
    x = float(x0)
    e = next(e for e in self.fields if (e.lo < x <= e.hi if inward else e.lo <= x < e.hi))
    out = about(self, x0, s, inward)
    last.pop("p", None)
    if e.f.shape[1] > 2 * self.short:
        v = next(v for v in e.pieces if v.lo <= x <= v.hi)
        last["p"] = (float(v.x0), float(v.s), float(self.reach(v.f[None])))
    return out


def ray_(self, y, x0, xto, sgn):
    step = R.Series.__init__
    def init(series, xs, s, lo, hi, f):
        step(series, xs, s, lo, hi, f)
        if "p" in last and series.f.shape[0] == 1:
            xc, w, r = last.pop("p")
            end = hi if float(s) > 0 else lo
            seen.append((sgn, float(xs), end, xc, w, r, abs(end - xc) / (w * r)))
    R.Series.__init__ = init
    try:
        return ray(self, y, x0, xto, sgn)
    finally:
        R.Series.__init__ = step


R.Map.c_about, R.Map.ray = c_about, ray_
R.Map(sys.argv[2], bits=53)
for sgn in (-1, 1):
    mine = [v for v in seen if v[0] == sgn]
    out = [v for v in mine if v[6] > 1]
    print(f"w^{'+' if sgn > 0 else '-'}: {len(mine)} steps on pieces, {len(out)} end outside their piece", flush=True)
    if out:
        print(f"  x from {min(v[2] for v in out):.4f} to {max(v[2] for v in out):.4f}; piece half widths {min(v[4] for v in out):.1e} .. {max(v[4] for v in out):.1e}; worst {max(v[6] for v in out):.1f} times the reach")
    if mine:
        print(f"  all pieces: x {min(v[1] for v in mine):.4f}..{max(v[1] for v in mine):.4f}, half width {min(v[4] for v in mine):.1e}..{max(v[4] for v in mine):.1e}, farthest step {max(v[6] for v in mine):.2f} of the reach")
