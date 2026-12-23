import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
cc.OUT = "/home/nathan/Source/out-1236"
s, zh, zl = cc.fixture(32, cc.OUT)
zh, zl = np.asarray(zh), np.asarray(zl)
ch, cl = cd.lift(s, zh, zl)
Jh, Jl = [np.asarray(x) for x in s.jacobian(zh, zl)]
Ch, Cl = [np.asarray(x) for x in s.jacobian_c(ch, cl, 0.0, 0.0)]
np.savez(sys.argv[1], Jh=Jh, Jl=Jl, Ch=Ch, Cl=Cl)
def nz(h, l):
    m = h != 0
    o = np.lexsort((l[m], h[m]))
    return h[m][o], l[m][o]
a = nz(np.concatenate([Jh.ravel()] * 2), np.concatenate([Jl.ravel()] * 2)); b = nz(Ch.ravel(), Cl.ravel())
print(sys.argv[1], "real J lo == complex J lo (multiset):", np.array_equal(a[1], b[1]), "hi:", np.array_equal(a[0], b[0]), flush=True)
