"""S11 input: the D 3.05 M 256 state resampled to M 160 by hpkernel.driver.resample_z (exact), same nodes and segs.
Prints the real residual |F| of both states and of a control (one block of the M 256 state rolled by one entry before
the resample), which must be far larger than the clean resample's."""
import json, sys
import numpy as np
from hpkernel.driver import dd_norm, load, make_solver, resample_z, save

SRC, OUT = sys.argv[1], sys.argv[2]
zh, zl, m = load(SRC)
K = len(m["nodes"])
M0, M1 = m["M"], 160
assert zh.size == 4 * (K + 1) * M0 + 1, (zh.size, K, M0)


def solver(M):
    s = make_solver(m["D"], M, nodes=m["nodes"], kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=8)
    s.set_segs(m["segs"])
    return s


s0 = solver(M0)
print(f"M {M0}: n {zh.size}, |F| {float(dd_norm(*s0.residual(zh, zl))):.3e}", flush=True)
nh, nl = resample_z(zh, M0, M1, K)
assert nh.size == 4 * (K + 1) * M1 + 1
s1 = solver(M1)
print(f"M {M1}: n {nh.size}, complex_len {s1.complex_len()}, |F| {float(dd_norm(*s1.residual(nh, nl))):.3e}", flush=True)
bad = np.array(zh)
bad[40 * M0:41 * M0] = np.roll(bad[40 * M0:41 * M0], 1)
bh, bl = resample_z(bad, M0, M1, K)
fc = float(dd_norm(*s1.residual(bh, bl)))
print(f"control (block 40 rolled by one entry): |F| {fc:.3e}", flush=True)
m1 = dict(m, M=M1)
save(OUT, nh, nl, m1)
print("saved", OUT, "meta M", m1["M"], "nodes", len(m1["nodes"]), flush=True)
