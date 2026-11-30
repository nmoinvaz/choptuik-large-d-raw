"""#1129 scratch: the factored residual's centre and horizon blocks at a state, field by field, and their difference
(centre series minus horizon series at x_l, the node cancelled), at two_pi 1 and 0."""
import sys
import numpy as np
import mpmath as mp
sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
from factored_check import factored_z, make_fact, kernel_report
from octo_corrector import load_o, o8
print(kernel_report())
z8, meta = load_o(sys.argv[1])
kc, ks = int(sys.argv[2]), int(sys.argv[3])
M = int(meta["M"])
zf = o8(factored_z(z8, meta))
def ex(F, i):
    with mp.workprec(64 * 53):
        return mp.fsum(mp.mpf(float(np.asarray(p)[i])) for p in F)
for tp in (1, 0):
    s = make_fact(meta, kc, ks, 1.0, 2, two_pi=tp)
    F = [np.asarray(p) for p in s.residual_s([np.ascontiguousarray(p) for p in zf])]
    out = []
    for f, name in enumerate("pmc"):
        c = [ex(F, f * M + j) for j in range(M)]
        h = [ex(F, 3 * M + f * M + j) for j in range(M)]
        out.append(f"{name}: |C| {float(max(map(abs, c))):.3e} |H| {float(max(map(abs, h))):.3e} "
                   f"|C-H| {float(max(abs(a - b) for a, b in zip(c, h))):.3e}")
    print(f"two_pi {tp}: " + "; ".join(out), flush=True)
