"""hchk.py STATE.npz...: max |F| of form S's horizon block (and of all other blocks) at the state, for each horizon
Moebius parameter hmob and horizon series length ks. --mutate=nomob passes hmob 0 everywhere: the columns must agree."""
import sys
import numpy as np
import form_s as fs
from octo_corrector import load_o
from mpmath import mp

mutate = "--mutate=nomob" in sys.argv
opt = dict(a.split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
for path in [a for a in sys.argv[1:] if not a.startswith("--")]:
    z, meta = load_o(path)
    M, nodes = int(meta["M"]), list(meta["nodes"])
    K = len(nodes)
    with mp.workdps(60):
        D = mp.mpf(meta["D_str"])
    print(f"{path}: M {M}, nodes {nodes}, kf {meta['kfreeze']}, state's hmob {meta['hmob']}, kc {meta['kc']}", flush=True)
    for hmob in [float(x) for x in opt.get("--hmob", "8,4,0").split(",")]:
        for ks in [int(x) for x in opt.get("--ks", "300,500,700").split(",")]:
            s = fs.make_solver_s(D, M, nodes, segs=meta["segs"], mob=0.0 if mutate else hmob, kt=int(meta["kt"]),
                                 kc=int(meta["kc"]), ks=ks, threads=5, kfreeze=int(meta["kfreeze"]))
            b = fs.blocks_s(s.residual_s(z), M, K)
            print(f"  hmob {hmob:g} ks {ks}: horizon |F| {b[K]:.3e}, other blocks {max(b[:K]):.3e}", flush=True)
