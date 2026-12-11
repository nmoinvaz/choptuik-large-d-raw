#!/usr/bin/env python3
"""Desk diagnosis of a lift's start (no Newton): per-block max|F| of the resampled start, the converged lower-M state and
the resample round trip.  python start_diag.py LABEL STATE_LOW.npz M_NEW [--threads=2]
Blocks of F (4M rows each): 0 centre series at node 0, 1..K-1 Taylor step node b-1 -> b, K horizon series; last row the
phase row.  Blocks of z (M each): 0 p1, 1 c0, 2+4(b) .. p,m,a,c of node b, 4K+2 m_h, 4K+3 a_h; last entry Delta."""
import sys
import numpy as np
from hpkernel.driver import load, make_solver, resample_z, block_norms

label, path, Mn = sys.argv[1], sys.argv[2], int(sys.argv[3])
threads = int([a for a in sys.argv if a.startswith("--threads=")][0][10:]) if any(a.startswith("--threads=") for a in sys.argv) else 2
zh, zl, m = load(path)
D, Mo, nodes = m["D"], m["M"], list(m["nodes"])
K = len(nodes)
kw = dict(nodes=nodes, kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=threads)
print(f"== {label}: D {D}, state {path.split('/')[-1]}, M {Mo} -> {Mn}")
print(f"plan inputs: K {K} nodes {nodes[0]}..{nodes[-1]}, kt {m['kt']} kc {m['kc']} ks {m['ks']}, L(M{Mo}) {len(zh)}")


def fnorms(s, zh, zl):
    Fh, Fl = s.residual(zh, zl)
    F = np.asarray(Fh) + np.asarray(Fl)
    return block_norms(s, np.asarray(Fh), np.asarray(Fl)), float(np.abs(F).max())


# converged lower-M state on its own stored plan
s0 = make_solver(D, Mo, **kw)
segs0 = m.get("segs")
s0.set_segs(segs0)
b0, mx0 = fnorms(s0, zh, zl)
n0 = sum(len(g) - 1 for g in segs0)
print(f"M {Mo} stored plan: steps {n0}, segs per block min/max {min(len(g)-1 for g in segs0)}/{max(len(g)-1 for g in segs0)}; max|F| {mx0:.2e}")

# resampled start on its own plan (as lift does)
zn, zln = resample_z(zh + zl, Mo, Mn, K)
s1 = make_solver(D, Mn, **kw)
segs1 = s1.plan(zn, zln, 1e-30, 0.05)
s1.set_segs(segs1)
b1, mx1 = fnorms(s1, zn, zln)
n1 = sum(len(g) - 1 for g in segs1)
print(f"M {Mn} start, plan from the resampled z: L {len(zn)}, steps {n1}, segs per block min/max {min(len(g)-1 for g in segs1)}/{max(len(g)-1 for g in segs1)}; max|F| {mx1:.2e}")
# the same start on the lower-M plan (same segs) to separate the plan from the resample
s1b = make_solver(D, Mn, **kw)
s1b.set_segs(segs0)
b1b, mx1b = fnorms(s1b, zn, zln)
print(f"M {Mn} start on the M {Mo} plan: max|F| {mx1b:.2e}")

# round trip
zr, _ = resample_z(zn, Mn, Mo, K)
dz = np.abs(zr - (zh + zl))
Mz = Mo
names = ["p1", "c0"] + [f"{f}{b}" for b in range(K) for f in "pmac"] + ["m_h", "a_h"]
print("\nblock | max|F| M%d own | max|F| M%d start | on M%d plan | z block | round-trip max|dz| | max|z|" % (Mo, Mn, Mo))
for b in range(K + 1):
    zb = [j for j in range(4 * (K + 1)) if (j < 2 and b == 0) or (2 <= j < 2 + 4 * K and b >= 1 and (j - 2) // 4 == b - 1 and False)]
    lab = "centre" if b == 0 else ("horizon" if b == K else f"step {b-1}->{b}")
    print(f"{b:2d} {lab:9s} {b0[b]:.2e} {b1[b]:.2e} {b1b[b]:.2e}")
print(f"phase row {b0[-1]:.2e} {b1[-1]:.2e} {b1b[-1]:.2e}")
print("\nz block (M entries) round trip M%d -> M%d -> M%d, max|dz| and max|z|:" % (Mo, Mn, Mo))
for j, nm in enumerate(names):
    blk = slice(j * Mz, (j + 1) * Mz)
    print(f"{j:3d} {nm:5s} {dz[blk].max():.2e} {np.abs(zh[blk]+zl[blk]).max():.2e}")
print(f"Delta {dz[-1]:.2e}")
print(f"overall round trip max|dz| {dz.max():.2e}")
