#!/usr/bin/env python3
"""#542: |F| of a stored state in this machine's layout: python3 -I diag_F.py HPDIR STATE.npz KF  (fmax 1e-17, so it returns)."""
import sys

hp, state, kf = sys.argv[1], sys.argv[2], int(sys.argv[3])
sys.path.insert(0, hp)
import numpy as np  # noqa: E402
import hpkernel  # noqa: E402
import modecount_common as C  # noqa: E402

print("hp", hp, "hpkernel", hpkernel.__file__)
zh, zl, meta = C.load(state)
print("meta keys", sorted(meta.keys()))
print("meta F (stored)", meta.get("F"), "M", meta["M"], "D", meta["D"], "ks", meta.get("ks"))
st = C.setup(state, threads=8, kf=kf, fmax=1e-17)
print("F_in %.3e  F %.3e" % (st.F_in, st.F))
