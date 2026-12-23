import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
exec(open("diag_lu4.py").read().split("rng = ")[0])
n2 = 2 * n
# doubled matrix from the real J: re quadrant at the complex layout positions
def emb(J, q):
    A = np.zeros((n2, n2))
    rows = np.array([rmap[i] for i in range(n)]); cols = np.array(pos)
    A[np.ix_(rows, cols)] = J
    return A
Ah = emb(Jh, 0); Al = emb(Jl, 0)
# imaginary quadrant: copy of real J on the remaining rows and columns, in order
rr = np.array([rmap[i] for i in range(n)]); cc_ = np.array(pos)
ri = np.setdiff1d(np.arange(n2), rr); ci = np.setdiff1d(np.arange(n2), cc_)
Ah[np.ix_(ri, ci)] = Jh; Al[np.ix_(ri, ci)] = Jl
rng = np.random.default_rng(1)
bh = rng.standard_normal(n); bl = bh * 1e-17 * rng.standard_normal(n)
np.savez("lu5.npz", Jh=Jh, Jl=Jl, Ah=Ah, Al=Al, bh=bh, bl=bl, rr=rr, cc=cc_)
