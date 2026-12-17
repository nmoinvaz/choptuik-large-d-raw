import sys
import numpy as np
# usage: python -I dz_steps.py STATE0.npz STATE1.npz [STATE2.npz ...]
# prints max|dz| of each step, dz = (zh + zl) of the later state less the earlier one (double-double parts differenced
# apart, then summed), and the Delta entry's change. t5's floor rule: a Newton step that cuts |F| by less than 10x with
# max|dz| at most 1e-12 is the floor.
def load(p):
    d = np.load(p)
    return d["zh"], d["zl"]
prev = load(sys.argv[1])
for k, p in enumerate(sys.argv[2:], 1):
    cur = load(p)
    dz = (cur[0] - prev[0]) + (cur[1] - prev[1])
    print("step %d: max|dz| %.3e, Delta entry %+.3e, n %d" % (k, np.abs(dz).max(), dz[-1], len(dz)))
    prev = cur
