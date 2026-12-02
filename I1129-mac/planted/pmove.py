"""Step sizes between chord iterates by block (M 48, 6 blocks + Delta), summed exactly from the 8 parts."""
import sys
from fractions import Fraction
import numpy as np

def load(p):
    z = np.load(p)
    parts = [z["zh"], z["zl"]] + [z[f"z{i}"] for i in range(2, 8)]
    return [sum(Fraction(float(q[i])) for q in parts) for i in range(len(z["zh"]))]

a, b = load(sys.argv[1]), load(sys.argv[2])
M = 48
d = [float(y - x) for x, y in zip(a, b)]
for k in range(6):
    blk = d[k * M:(k + 1) * M]
    print(f"block {k}: max|step| {max(abs(v) for v in blk):.4e} at harmonic {int(np.argmax(np.abs(blk)))}")
print(f"Delta: step {d[288]:+.10e}")
