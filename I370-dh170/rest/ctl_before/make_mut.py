#!/usr/bin/env python3
"""Mutated copies of the OLD gslow_svd.py (main 619b84aa): one injected error each, to show the old script cannot fail on it.
usage: make_mut.py <old gslow_svd.py> <out dir>"""
import os
import sys

old, out = sys.argv[1], sys.argv[2]
src = open(old).read()
MUT = {
    # labels() takes the odd harmonics in descending order, everywhere (finding 2)
    "labels": ("    odd, even = UM.harmonics(M)\n    no = len(odd)\n\n    def lab(i, names):",
               "    odd, even = UM.harmonics(M)\n    odd = odd[::-1]\n    no = len(odd)\n\n    def lab(i, names):"),
    # the scaled inverse mapped back with dr and dc exchanged (finding 3)
    "scaled": ("Y[i, j] * dc[i] * dr[j]", "Y[i, j] * dr[i] * dc[j]"),
    # Weyl radius as the largest entry of R, not its 2-norm
    "weyl": ("delta = float(np.linalg.norm(R, 2))", "delta = float(R.max())"),
    # precond bound from the solution's midpoints, not its upper bounds
    "precond": ("gp = max(float(abs(gsp[i, j]).upper()) for", "gp = max(float(abs(gsp[i, j].mid()).upper()) for"),
}
for name, (a, b) in MUT.items():
    assert src.count(a) == 1, (name, src.count(a))
    with open(os.path.join(out, f"gslow_svd_{name}.py"), "w") as fh:
        fh.write(src.replace(a, b))
print("made", ", ".join(MUT))
