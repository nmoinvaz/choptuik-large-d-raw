"""|F| of a state with one segment's plan replaced by a fresh plan's (tol 1e-32, hmax 0.05), outward layout, the
designed chart as stored; localizes the stored plan's error by segment.

    python3 segswap.py HP_DIR STATE.npz
"""
import sys
sys.path[:0] = [sys.argv[1], sys.argv[1] + '/i1274']
import mode_matched as MMD  # noqa: E402
from hpkernel.driver import load  # noqa: E402

zh, zl, m = load(sys.argv[2])
M, nodes = int(m['M']), list(m['nodes'])
s = MMD.make(m, 8, match_node=None)
s.set_tilt(*m['valley'], list(m['h']), [0.0] * M, list(m['hp']), [0.0] * M, 0, None)
own = [list(g) for g in s.plan(zh, zl, 1e-32, 0.05)]
st = [list(g) for g in m['segs']]


def F(segs):
    s.set_segs(segs)
    return MMD.residual_max(s, zh, zl)


print(f"{sys.argv[2].split('/')[-1]}: stored plan {sum(len(g) - 1 for g in st)} steps |F| {F(st):.2e}; fresh plan "
      f"{sum(len(g) - 1 for g in own)} steps |F| {F(own):.2e}")
for i in range(len(st)):
    a = [own[j] if j == i else st[j] for j in range(len(st))]
    print(f"segment {i:2d} [{nodes[i]:.4g}, {nodes[i + 1]:.4g}]: steps {len(st[i]) - 1} stored, {len(own[i]) - 1} fresh; "
          f"|F| with the fresh one {F(a):.2e}", flush=True)
