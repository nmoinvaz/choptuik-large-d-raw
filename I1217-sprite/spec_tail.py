"""Spectral tails of the stored states: for each state, field and node, the largest |harmonic| in bands of k (full-grid rfft of the
half-grid field extended with its parity), relative to the field's largest harmonic. Also p1 and c0 of the centre.
Usage: spec_tail.py STATE_REL ...   (paths under ~/raw1217/)"""
import sys
import numpy as np
sys.path.insert(0, "/home/sprite/out1217")
import lib1217 as L
RAW = "/home/sprite/raw1217/"
bands = [(0, 8), (9, 40), (41, 100), (101, 160), (161, 240), (241, 320)]
def spec(f):
    F = np.abs(np.fft.rfft(f)) / len(f)
    return F
print("state | field @node: max|harmonic| per band", bands)
for rel in sys.argv[1:]:
    S = L.load(RAW + rel); M = S["M"]
    print(f"\n{rel.split('/')[-1]} D {S['D']} M {M}")
    for nm, f in (("p1", L.odd(S["p1"])), ("c0", L.even(S["c0"]))):
        F = spec(f); mx = F.max()
        print(f"  {nm:3s} centre  max {mx:.3e}  tails/max: " + " ".join(f"{F[lo:hi+1].max()/mx:.1e}" for lo, hi in bands))
    for b in (0, 3, 5, 6, 7, 10, 15, 19, 20):
        fl = L.node(S, b)
        row = []
        for nm, f in zip("pmac", fl):
            F = spec(f); mx = F.max()
            row.append(f"{nm}:{F[241:].max()/mx:.1e}/{F[101:161].max()/mx:.1e}")
        print(f"  node {b:2d} x={S['nodes'][b]:.5g}  tail k>240 / k 101-160 (relative to the field's max harmonic): " + "  ".join(row))
