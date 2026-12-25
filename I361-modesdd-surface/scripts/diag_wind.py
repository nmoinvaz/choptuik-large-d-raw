"""diag_wind.py CENTER.json J M: the winding of mode_dd's determinant along the contour, sampled so densely that the argument cannot turn by 2 pi unseen:
every side is cut in PIECES equal (or geometric) steps and each step halved until the argument moves by less than 0.7. Printed: the count and each side's part."""
import sys

import numpy as np

sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361msdd/solver/inner_conv")
import mode_dd as D  # noqa: E402

path, J, M = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); PIECES = int(sys.argv[4]) if len(sys.argv) > 4 else 48
C = D.Center(path, ""); om = float(C.om); B = D.Block(C, J, M, 0.7, "")
right = B.norm_inf() + 1; B64 = D.rescaled(B.floats(), 0.85 / 0.7, B.n); del B
top = om * (1 + 1e-9); line = -0.1
xs = [float(v) for v in line + np.geomspace(right - line, 0.6, PIECES)]; xs[0] = right
sides = dict(right=[complex(right, y) for y in np.linspace(0, top, 5)], top=[complex(x, top) for x in xs + [line]], line=[complex(line, y) for y in np.linspace(top, 0, PIECES + 1)])
cache = {}


def f(z):
    if z not in cache: cache[z] = D.log_f(B64, z)[0]
    return cache[z]


turn = lambda a, b: float(np.angle(np.exp(1j * (f(b).imag - f(a).imag))))
total = 0.0
for name, pts in sides.items():
    part, biggest, stack = 0.0, 0.0, list(zip(pts, pts[1:]))[::-1]
    while stack:
        a, b = stack.pop(); d = turn(a, b)
        if abs(d) < 0.7: part += d; biggest = max(biggest, abs(d)); continue
        m = (a + b) / 2; stack.append((m, b)); stack.append((a, m))
    total += part
    print(f"side {name}: the argument turns by {part:.4f}, largest step {biggest:.2f}, {len(cache)} points so far", flush=True)
print(f"count {total / np.pi:.4f} from {len(cache)} points", flush=True)
