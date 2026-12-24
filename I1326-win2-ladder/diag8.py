"""a start under the quotient tail: max |F| per block, and the change of each block from ks 500 to ks 700: START R.json"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C, with_tail
from ladder_solve import setup
from octo_corrector import load_o
mp.mp.dps = 60
z8, meta = load_o(sys.argv[1])
quot, K = json.load(open(sys.argv[2]))["quotients"], len(meta["nodes"])
z, q = with_tail([C(np.array(v)) for v in z8[:4]], 32, 5, 23, None, quot)
F = {}
for ks in (500, 700):
    c = setup(meta, "74", 5, ks, 2, z[0])
    c.tie_tail({n: v for n, v in q.items() if n > 5})
    F[ks] = [np.asarray(v) for v in c.F(z)]
block = lambda v: " ".join(f"{np.abs(v[96 * b:96 * (b + 1)]).max():.1e}" for b in range(K + 1))
print(f"hmob {meta['hmob']:g}: |F| at ks 500 by block, center to horizon: {block(F[500][0])}")
print(f"|F(ks 700) - F(ks 500)| by block: {block(sum(y - x for x, y in zip(F[500], F[700])))}")
