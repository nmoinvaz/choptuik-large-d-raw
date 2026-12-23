import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
cc.OUT = "/home/nathan/Source/out-1236"
s, zh, zl = cc.fixture(32, cc.OUT)
zh, zl = np.asarray(zh), np.asarray(zl)
ch, cl = cd.lift(s, zh, zl)
def nz(a):
    a = np.asarray(a).ravel(); return np.sort(a[a != 0])
def same(a, b, name):
    a, b = nz(a), nz(b)
    ok = len(a) == len(b) and np.array_equal(a, b)
    print(f"{name}: nonzero counts {len(a)} {len(b)}, multisets equal {ok}" + ("" if ok or len(a) != len(b) else f", max |diff| {float(np.abs(a - b).max()):.2e}"), flush=True)
Jh, Jl = s.jacobian(zh, zl)
n = len(zh)

Ch, Cl = s.jacobian_c(ch, cl, 0.0, 0.0)
print("real J", np.asarray(Jh).shape, "complex J", np.asarray(Ch).shape, flush=True)
twice = lambda a: np.concatenate([np.asarray(a).ravel()] * 2)
same(Ch, twice(Jh), "J hi: complex vs 2x real")
same(Cl, twice(Jl), "J lo: complex vs 2x real")
s.newton(zh, zl)
Hs, Ls = s.residual_jet([zh], [zl], 2, 0)
s.factor_c(ch, cl, 0.0, 0.0)
HC, LC = s.residual_jet_c([ch], [cl], 2, 0.0, 0.0, 0, 0)
for k in (1,):
    same(HC[k], twice(Hs[k]), f"jet {k} hi")
    same(LC[k], twice(Ls[k]), f"jet {k} lo")
