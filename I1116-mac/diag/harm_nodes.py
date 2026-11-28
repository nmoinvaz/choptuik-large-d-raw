import sys, numpy as np
sys.path.insert(0, "/Users/nathan/Source/choptuik-i1116/solver/matter"); sys.argv = ["x"]
import ell_coll as ec
I = "/Users/nathan/Source/i1116-work/in/"
for rec, st, D in (("l1kc31r1025.jsonl", "sol_l1kc31r1025_D10.5000.npy", 10.5), ("l1kc55k035m.jsonl", "sol_l1kc55k035m_D16.0000.npy", 16.0),
                   ("l1kc127k070w2.jsonl", "sol_l1kc127k070w2_D23.0000.npy", 23.0)):
    S, z, info = ec.load_state(I + rec, I + st, D)
    f = S.fields(z); tau = ec.Tau(S.kc, S.N, f["Delta"])
    print(f"D {D} k_c {S.kc}: |c_k| / max|c| of p, q at x = node:")
    for name, x, s_ in [("centre q", 0.0, None)] + [(f"node {x}", x, st_) for x, st_ in zip(S.nodes, f["states"])]:
        if s_ is None:
            vec = {"q": tau.spec(f["d"], "odd")}
        else:
            vec = {"p": tau.spec(s_[0], "odd"), "q": tau.spec(s_[4], "odd")}
        if name not in ("centre q", "node 0.02", "node 0.1", "node 0.3", "node 0.6", "node 0.9"):
            continue
        out = []
        for fn, c in vec.items():
            m = len(tau.k["odd"]); a = np.sqrt(c[:m] ** 2 + c[m:] ** 2); a /= a.max()
            ks = tau.k["odd"]; pick = [k for k in (1, 5, 11, 21, 31, 41, 55, 63, 95, 127) if k <= S.kc]
            out.append(f"{fn}: " + " ".join(f"{k}:{a[list(ks).index(k)]:.0e}" for k in pick))
        print(f"   {name:10s} " + " | ".join(out))
