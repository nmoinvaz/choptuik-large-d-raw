"""M 512 start state of a lift: the M 384 input resampled as highm_check.lift does, planned from itself (plan(zh, zl, 1e-30, 0.05)).
Round 1 (I1231-mm5) kept no stalled M 512 state of D 3.04315 and 3.04335; this is the state its first Newton call began from
(|F| 1.8e-6 at 3.04315), which that call left at 1.67e-6.
    python make_start.py IN_M384.npz OUT_M512.npz [--threads=4]   (cwd: the hp directory of the build)"""
import sys
import numpy as np
from hpkernel.driver import dd_norm, load, make_solver, resample_z, save
opt = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
zh, zl, m = load(args[0])
D, Mo, nodes = m["D"], m["M"], list(m["nodes"])
M = 512
th = int(opt.get("threads", 4))
s0 = make_solver(D, Mo, nodes=nodes, kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=th)
s0.set_segs(m["segs"])
print(f"D {D} input M {Mo}: |F| {dd_norm(*s0.residual(zh, zl)):.3e}, kc {m['kc']} ks {m['ks']} kt {m['kt']} nodes {nodes}", flush=True)
zh, zl = resample_z(zh + zl, Mo, M, len(nodes))
s = make_solver(D, M, nodes=nodes, kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=th)
segs = s.plan(zh, zl, 1e-30, 0.05)
s.set_segs(segs)
print(f"D {D} M {M}: steps {len(segs)}, |F| {dd_norm(*s.residual(zh, zl)):.3e}", flush=True)
save(args[1], np.asarray(zh), np.asarray(zl), dict(D=D, M=M, nodes=nodes, kt=m["kt"], kc=m["kc"], ks=m["ks"], segs=s.get_segs()))
