"""two solved states in one system (ties from START, plan from each in turn): |F| by block, and how the states differ: START R.json KF A B"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C, with_tail
from ladder_solve import setup
from octo_corrector import load_o
mp.mp.dps = 80
start, meta = load_o(sys.argv[1])
quot, kf = json.load(open(sys.argv[2]))["quotients"], int(sys.argv[3])
S = {k: load_o(p)[0] for k, p in zip("AB", sys.argv[4:6])}
M, K = 32, len(meta["nodes"])
_, q = with_tail([C(np.array(v)) for v in start[:4]], M, 5, 23, None, quot)
if len(sys.argv) > 6:
    _, other = with_tail([C(np.array(v)) for v in load_o(sys.argv[6])[0][:4]], M, 5, 23, None, quot)
    print("tail ratios from the two starts differ, relative:", " ".join(f"{n}:{abs(other[n] / q[n] - 1):.1e}" for n in (7, 9, 11, 13)))
    q = other
full = {k: [mp.fsum(mp.mpf(float(v[i])) for v in z) for i in range(3 * M * (K + 1) + 1)] for k, z in S.items()}
d = [float(a - b) for a, b in zip(full["A"], full["B"])]
blk = lambda v: " ".join(f"{np.abs(np.asarray(v[i:j])).max():.0e}" for i, j in [(0, M), (M, 2 * M)] + [(2 * M + 3 * M * n, 2 * M + 3 * M * (n + 1)) for n in range(K)] + [(2 * M + 3 * M * K, 3 * M * (K + 1))])
print("A - B by block (p1 c0 nodes mh):", blk(d), "Delta", f"{d[-1]:+.3e}")
for k in S:
    c = {n: mp.fsum(full[k][i] * mp.expjpi(mp.mpf(n * i) / M) for i in range(M)) for n in range(1, M, 2)}
    print(k, "r3 r5", mp.nstr(c[3] / c[1], 12), mp.nstr(c[5] / c[3], 12), "harmonics 25 to 31 over 1:", " ".join(mp.nstr(abs(c[n] / c[1]), 2) for n in (25, 27, 29, 31)))
for who in "AB":
    z = [C(np.array(v)) for v in S[who][:4]]
    c = setup(meta, "74", kf, 500, 1, z[0])
    c.tie_tail({n: v for n, v in q.items() if n > kf})
    for k in S:
        f = np.asarray(c.F([C(np.array(v)) for v in S[k][:4]])[0])
        print(f"plan of {who}: |F({k})| by block (p1 c0 nodes mh):", blk(f), flush=True)
