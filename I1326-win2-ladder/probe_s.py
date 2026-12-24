"""ladder_reduce.py with the same arguments; at the end print the run's own max |F|, with the run's system, its ties and a fresh system"""
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np
import ladder_reduce
from ladder_reduce import C
from ladder_solve import setup

finish = ladder_reduce.finish


def look(c, z, nF, meta, out, extra):
    f = lambda c: float(np.abs(np.asarray(c.F(z)[0])).max())
    size = " ".join(f"{np.abs(np.asarray(q)).max():.0e}" for q in z)
    print(f"PROBE parts of z: {len(z)} ({size}); max |F| in the run's own system {f(c):.1e}", flush=True)
    new = setup(dict(meta, D=float(c.D)), c.D_str, c.kw["kfreeze"], c.kw["ks"], c.kw["threads"], z[0])
    new.tie = c.tie
    print(f"PROBE max |F| with a new system and the run's ties {f(new):.1e}", flush=True)
    np.savez(out + ".tie.npz", *c.tie, segs=np.array(str(c.segs)))
    return finish(c, z, nF, meta, out, extra)


ladder_reduce.finish = look
_at = ladder_reduce.Reduced.at


def at(self, z, s, t, tol, it_max=25, show=False):
    got = _at(self, z, s, t, tol, it_max, show)
    if got:
        print(f"PROBE s: in |s0| {np.abs(s[0]).max():.1e} |s1| {np.abs(s[1]).max():.1e}; out |s0| {np.abs(got[1][0]).max():.1e} |s1| {np.abs(got[1][1]).max():.1e} "
              f"|s0+s1| {np.abs(got[1][0] + got[1][1]).max():.1e}; {got[3]} steps", flush=True)
    return got


ladder_reduce.Reduced.at = at
sys.exit(ladder_reduce.main(sys.argv[1:]))
