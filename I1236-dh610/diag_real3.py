import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
cc.OUT = "/home/nathan/Source/out-1236"
s, zh, zl = cc.fixture(32, cc.OUT)
zh, zl = np.asarray(zh), np.asarray(zl)
ch, cl = cd.lift(s, zh, zl)
bl, tail = cd.blocks(s, 32)
def unlift(h):
    h = np.asarray(h)
    re = [h[a:a + (b - a) // 2] for a, b in bl] + [h[tail:tail + 1]]
    im = [h[a + (b - a) // 2:b] for a, b in bl] + [h[tail + 1:tail + 2]]
    return np.concatenate(re), np.concatenate(im)
def bits(a, b): return int(np.sum(np.asarray(a) != np.asarray(b)))
print("state: unlift(lift z) == z:", bits(unlift(ch)[0], zh) == 0, "imag max", float(np.abs(unlift(ch)[1]).max()), "len", len(zh), len(ch), flush=True)
s.newton(zh, zl)
Hs, Ls = s.residual_jet([zh], [zl], 2, 0)
s.factor_c(ch, cl, 0.0, 0.0)
HC, LC = s.residual_jet_c([ch], [cl], 2, 0.0, 0.0, 0, 0)
for k in (0, 1):
    rh, ih = unlift(HC[k]); rl, il = unlift(LC[k])
    print(f"jet {k}: len real {len(Hs[k])}, unlifted {len(rh)}; imag max {float(np.abs(ih).max()):.1e}; hi bits differing {bits(rh, Hs[k])}, lo {bits(rl, Ls[k])}; rel {cc.rel(rh, rl, Hs[k], Ls[k]):.2e}; |H| {float(np.linalg.norm(Hs[k])):.2e}", flush=True)
