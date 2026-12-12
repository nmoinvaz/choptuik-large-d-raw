"""time one M = 5 residual (hier.demixed_multi) at the second zero's M = 3 point, with a given (B5, C5)"""
import sys, time
import numpy as np
sys.path.insert(0, ".")
import hier
b5, c5 = float(sys.argv[1]), float(sys.argv[2])
x = np.array([3.770594553, 1.128592497, 0.280366556, 0.010353517, b5, c5])
for radii in ([0.2], [0.1129]):
    t = time.time()
    out = hier.demixed_multi(x, 5, radii)
    print(f"radii {radii}: {time.time() - t:.1f} s; " + "; ".join(f"r1={k}: |r| {np.linalg.norm(v):.3e}" for k, v in out.items()), flush=True)
