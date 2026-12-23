import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
s, zh, zl = cc.fixture(32, "/home/nathan/Source/out-1236")
zh, zl = np.asarray(zh), np.asarray(zl)
ch, cl = cd.lift(s, zh, zl)
def nz(a):
    a = np.asarray(a).ravel(); return np.sort(a[a != 0])
def same(a, b, name):
    a, b = nz(a), nz(b)
    ok = len(a) == len(b) and np.array_equal(a, b)
    d = float(np.abs(a - b).max()) if len(a) == len(b) and len(a) else float('nan')
    print(f"{name}: counts {len(a)} {len(b)} equal {ok} maxdiff {d:.2e}", flush=True)
r = s.residual(zh, zl); rc = s.residual_c(ch, cl, 0.0, 0.0)
print(type(r), len(r), type(rc), len(rc))
same(r[0], rc[0], "F hi"); same(r[1], rc[1], "F lo")
s.newton(zh, zl); s.factor_c(ch, cl, 0.0, 0.0)
H, L = s.residual_jet([zh], [zl], 3, 0)
HC, LC = s.residual_jet_c([ch], [cl], 3, 0.0, 0.0, 0, 0)
for k in range(len(H)):
    same(H[k], HC[k], f"jet{k} hi"); same(L[k], LC[k], f"jet{k} lo")
print("lengths", len(H[1]), len(HC[1]))
a, b = np.asarray(H[1]), np.asarray(HC[1]); al, bl = np.asarray(L[1]), np.asarray(LC[1])
print("hi elementwise equal", np.array_equal(a, b if len(b)==len(a) else b[:len(a)]))
if len(a) == len(b):
    d = np.nonzero((a != b) | (al != bl))[0]
    print("n differing", len(d), "first", d[:20], "last", d[-5:])
else:
    print("complex nonzero idx first", np.nonzero(b)[0][:10], "real nz first", np.nonzero(a)[0][:10])
    print("real nz idx", np.nonzero(a)[0][-5:], "cplx nz idx", np.nonzero(b)[0][-5:])
M = 32
ia = np.nonzero(a)[0]; ib = np.nonzero(b)[0]
oa = ia[np.argsort(a[ia], kind="stable")]; ob = ib[np.argsort(b[ib], kind="stable")]
assert np.array_equal(a[oa], b[ob])
dl = al[oa] - bl[ob]
bad = np.nonzero(dl != 0)[0]
print("real idx -> cplx idx pairs differing:", len(bad), "of", len(oa))
for j in bad[np.argsort(-np.abs(dl[bad]))][:12]:
    print(f" real {oa[j]:5d} (blk {oa[j]//(4*M)}, off {oa[j]%(4*M)})  cplx {ob[j]:5d}  hi {a[oa[j]]:+.6e} lo diff {dl[j]:+.2e}")
blks = {}
for j in bad: blks[oa[j]//(4*M)] = blks.get(oa[j]//(4*M), 0) + 1
print("differing by real-row block", blks)
print("by offset-in-block ranges (of 4M=128, /M):", np.bincount((oa[bad] % (4*M))//M, minlength=4))
from fractions import Fraction
zq = [zh, zl, np.zeros_like(zh), np.zeros_like(zh)]
Q = s.residual_jet_q([tuple(zq)], 3, 0)
print("qd jet:", type(Q), len(Q), type(Q[1]), len(Q[1]))
for k in (1, 2):
    q = [np.asarray(x) for x in Q[k]]
    qt = [Fraction(0)] * len(q[0])
    def tof(parts, i): return sum((Fraction(float(p[i])) for p in parts), Fraction(0))
    ra = np.asarray(H[k]); rl = np.asarray(L[k]); ca = np.asarray(HC[k]); cl_ = np.asarray(LC[k])
    er_r = []; er_c = []
    for j in range(len(oa)):
        i = oa[j]; ic = ob[j]
        t = tof(q, i)
        rv = Fraction(float(ra[i])) + Fraction(float(rl[i])); cv = Fraction(float(ca[ic])) + Fraction(float(cl_[ic]))
        sc = abs(t) if t != 0 else Fraction(1)
        er_r.append(float(abs(rv - t) / sc)); er_c.append(float(abs(cv - t) / sc))
    er_r = np.array(er_r); er_c = np.array(er_c)
    print(f"jet{k} rel err vs qd (match by hi): real max {er_r.max():.2e} med {np.median(er_r):.2e} | complex max {er_c.max():.2e} med {np.median(er_c):.2e}")
