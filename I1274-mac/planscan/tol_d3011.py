"""|F| of nh3110r (D 3.011, M 320) on fresh plans of tol 1e-20 ... 1e-32 (hmax 0.05), the valley segment as stored
(the tilt chart sets its steps), outward layout. Run with hp/ as the working directory; output: tol_d3011.log.
Paths are the Mac scratchpad's at the time of the run (2026-12-12)."""
import sys
sys.path[:0] = ['.', 'i1274']
import mode_matched as MMD
from hpkernel.driver import load
zh, zl, m = load('/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/chk11/nh3110r_D3.0110_M320.npz')
M = int(m['M'])
s = MMD.make(m, 4, match_node=None)
s.set_tilt(0.005, 0.02, list(m['h']), [0.0]*M, list(m['hp']), [0.0]*M, 0, None)
st = [list(g) for g in m['segs']]
print('stored: steps', sum(len(g) - 1 for g in st))
for tol in (1e-20, 1e-22, 1e-24, 1e-26, 1e-28, 1e-30, 1e-32):
    p = [list(g) for g in s.plan(zh, zl, tol, 0.05)]
    # the valley segment as stored (its plan does not enter), the others fresh
    q = [st[i] if i == 6 else p[i] for i in range(len(st))]
    s.set_segs(q)
    print(f'tol {tol:.0e}: steps {sum(len(g) - 1 for g in q)} (seg 5 {len(q[5]) - 1}, segs 12-19 {sum(len(q[i]) - 1 for i in range(12, 20))}), |F| {MMD.residual_max(s, zh, zl):.2e}', flush=True)
