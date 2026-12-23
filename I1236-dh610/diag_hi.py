import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
s, zh, zl = cc.fixture(32, "/home/nathan/Source/out-1236")
zh, zl = np.asarray(zh), np.asarray(zl)
ch, cl = cd.lift(s, zh, zl)
s.newton(zh, zl); s.factor_c(ch, cl, 0.0, 0.0)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 9
H, L = s.residual_jet([zh], [zl], N, 0)
HC, LC = s.residual_jet_c([ch], [cl], N, 0.0, 0.0, 0, 0)
def nz(h, l):
    h = np.asarray(h); l = np.asarray(l)
    i = np.nonzero((h != 0) | (l != 0))[0]
    o = i[np.lexsort((l[i], h[i]))]
    return h[o], l[o]
for k in range(len(H)):
    a, al = nz(H[k], L[k]); b, bl = nz(HC[k], LC[k])
    if len(a) != len(b):
        print(k, "counts", len(a), len(b)); continue
    dh = int((a != b).sum()); dl = int((al != bl).sum())
    mx = float(np.max(np.abs((a + al) - (b + bl)) / np.maximum(np.abs(a), 1e-300))) if len(a) else 0
    print(f"jet{k}: n {len(a)} hi differ {dh} lo differ {dl} max rel diff {mx:.2e}", flush=True)
