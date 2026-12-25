"""where the walk's leftover residual sits: diag/where.py STATE.npz D QUOT.json (the stage's first points, M 32, kf 13)"""
import json, sys
import numpy as np
from second_walk import plain
from octo_corrector import load_o
from ladder_solve import C, setup
from ladder_reduce import Reduced, approach, with_tail

st, D = load_o(sys.argv[1]), sys.argv[2]
meta, M = dict(st[1]), int(st[1]["M"])
z = [C(np.array(q)) for q in plain([st], D, M, len(meta["nodes"]))[:4]]
z, q = with_tail(z, M, 13, 23, None, json.load(open(sys.argv[3]))["quotients"])
tie = {n: v for n, v in q.items() if n > 13}


def system(z):
    c = setup(meta, D, 13, 500, 4, z[0])
    c.tie_tail(tie)
    return c


z, nF, ok = approach(system(z), z, None, 14, 1e-6, False)
c = system(z)
o = (np.zeros(14), np.zeros(14))
for turn in range(3):
    r = Reduced(c, z, None, 14)
    z, s, S, it, nF = r.at(z, o, np.zeros(14), min(1e-31, 1e-13 / float(r.gv.max())))
    j = int(np.abs(s[0]).argmax())
    print(f"turn {turn}: Delta {z[0][-1]:.10f}, |s| {np.abs(s[0]).max():.2e} at direction {j} (gain {r.gv[j]:.0e}), "
          + "s " + " ".join(f"{v:.0e}" for v in s[0]), flush=True)
    c.plan(z[0], 1e-38)
F = np.asarray(r.F(z, o)[0])
print(f"|F| without s: {np.abs(F).max():.2e}")
where = ["center to 0.2"] + [f"0.{a} to 0.{a + 1}" for a in range(2, 7)] + ["0.7 to horizon"]
for b, name in enumerate(where):
    blk = F[3 * M * b:3 * M * (b + 1)]
    print(f"block {b} ({name}): " + ", ".join(f"{f} {np.abs(blk[j * M:(j + 1) * M]).max():.1e}" for j, f in enumerate("pmc")))
