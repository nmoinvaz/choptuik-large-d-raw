import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import s9_check as sc
M = int(sys.argv[1]); path = sys.argv[2]
s, zh, zl, M = sc.stored(path, 4)
ch, cl = cd.lift(s, zh, zl)
_, tail = cd.blocks(s, M)
for eta in (0.0, 1e-9, 1e-6, 1e-4, 1e-3, 1e-2, 0.03, 0.0625):
    fh = np.asarray(s.residual_c(ch, cl, eta, 0.0)[0])
    i = int(np.argmax(np.abs(fh)))
    print(f"M {M} eta {eta:g}: max|F| {np.abs(fh).max():.3e} at {i} (tail {tail}, n {len(fh)})", flush=True)
