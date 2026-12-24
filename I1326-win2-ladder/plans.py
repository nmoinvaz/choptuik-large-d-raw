"""two solved states under each one's own stored step plan, ties from START: |F| at both: START R.json A B"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from form_s import make_solver_s
from ladder_reduce import C, with_tail
from ladder_solve import setup
from octo_corrector import load_o
mp.mp.dps = 80
start, meta = load_o(sys.argv[1])
_, q = with_tail([C(np.array(v)) for v in start[:4]], 32, 5, 23, None, json.load(open(sys.argv[2]))["quotients"])
S = {k: load_o(p) for k, p in zip("AB", sys.argv[3:5])}
for who, (z, m) in S.items():
    c = setup(m, "74", 5, 500, 1, C(np.array(z[0])))
    c.segs = m["segs"]
    c.s = make_solver_s(c.D, c.M, c.nodes, segs=c.segs, mob=c.mob, **c.kw)
    c.tie_tail({n: v for n, v in q.items() if n > 5})
    print(f"plan stored with {who}: {len(c.segs)} segments;", " ".join(
        f"max |F({k})| {np.abs(np.asarray(c.F([C(np.array(v)) for v in y[:4]])[0])).max():.1e}" for k, (y, _) in S.items()), flush=True)
a, b = S["A"][1]["segs"], S["B"][1]["segs"]
print("the two plans are equal:", a == b, "; largest difference of a segment entry:",
      f"{np.abs(np.asarray(a) - np.asarray(b)).max():.1e}" if np.shape(a) == np.shape(b) else f"shapes {np.shape(a)} {np.shape(b)}")
