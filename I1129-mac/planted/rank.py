"""#1129 scratch: the dimension of the factored Jacobian's near-null space at a state, by inverse iteration: X = J^-1 B
for 8 random right-hand sides through the octo-double LU, then X's singular values (columns normalized). One
direction gives one large singular value; k near-null directions give k. The same with J^-T for the left space.
Usage: t_rank.py STATE.npz [kfreeze|none] [freeze_m] [two_pi]"""
import sys
import numpy as np
import mpmath as mp
sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
import form_s
from octo_corrector import load_o, o8
z8, mt = load_o(sys.argv[1])
kf = mt["kfreeze"] if len(sys.argv) < 3 else (None if sys.argv[2] == "none" else int(sys.argv[2]))
fm = int(mt.get("freeze_m", 0)) if len(sys.argv) < 4 else int(sys.argv[3])
tp = int(mt.get("two_pi", 1)) if len(sys.argv) < 5 else int(sys.argv[4])
M = int(mt["M"])
with mp.workdps(60):
    D = mp.mpf(mt["D_str"])
s = form_s.make_solver_s(D, M, mt["nodes"], kt=int(mt.get("kt", 36)), kc=int(mt["kc"]), ks=int(mt["ks"]), threads=2,
                         kfreeze=kf, segs=None, mob=float(mt["hmob"]))
s.set_two_pi(tp)
s.set_freeze_m(fm)
z = [np.ascontiguousarray(p) for p in o8(z8)]
L = len(z[0])
d, F, pmin, pmax = s.newton_s(list(z), 0)
print(f"kfreeze {kf}, freeze_m {fm}, two_pi {tp}: max |F| {np.abs(np.asarray(F[0])).max():.3e}, pivots {pmin:.3e} .. "
      f"{pmax:.3e}", flush=True)
rng = np.random.default_rng(1129)
for tr, name in ((False, "right J^-1 B"), (True, "left J^-T B")):
    X = []
    for _ in range(8):
        b = rng.standard_normal(L)
        x = np.asarray(s.olu_solve([b] + [np.zeros(L)] * 7, tr)[0])
        X.append(x)
    X = np.array(X).T
    nrm = np.linalg.norm(X, axis=0)
    sv = np.linalg.svd(X / nrm, compute_uv=False)
    print(f"  {name}: |x| {nrm.min():.3e} .. {nrm.max():.3e}; singular values of the normalized columns "
          + ", ".join(f"{v:.2e}" for v in sv), flush=True)
