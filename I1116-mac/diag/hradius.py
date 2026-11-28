# Radius of convergence of the background's horizon series (DSSEll.ssh_series, orders 0..K) for a state.
import sys, json, numpy as np
sys.path.insert(0, "/Users/nathan/Source/choptuik-i1116/solver/matter"); sys.path.insert(0, "/Users/nathan/Source/choptuik-i1116/solver")
from dss_ell import DSSEll, NODES_STD
rec, st, D, K = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
r = [json.loads(l) for l in open(rec) if l.strip() and json.loads(l).get("D") == D][-1] if rec.endswith(".jsonl") else json.load(open(rec))
z = np.load(st)
S = DSSEll(kc=r["kc"], nodes=NODES_STD, n=D - 2, ell=1, Delta_ref=z[-1], Ks=K, u0=r["u0"], rk=r.get("rk", 1))
f = S.fields(z)
om = np.array([2 * np.pi / f["Delta"]])
with np.errstate(all="ignore"):
    P, M, A, C, Q = S.ssh_series(f["mS"][None], f["aS"][None], f["qS"][None], om)
a2 = f["aS"] ** 2
c1 = (S.n - 1) * (a2 - 1) - 2 * S.L * a2 * f["qS"] ** 2          # c_x at x = 1
print(f"D {D} k_c {r['kc']} N {S.N} Delta {f['Delta']:.10f}: 1 - c_x(1) min {np.min(1 - c1):.4f} mean {np.mean(1 - c1):.4f} max {np.max(1 - c1):.4f}")
names = "pmacq"
for nm, X in zip(names, (P, M, A, C, Q)):
    nrm = np.array([np.max(np.abs(X[k][0])) for k in range(K + 1)])
    ks = np.arange(K + 1)
    est = [nrm[k] ** (-1.0 / k) if nrm[k] > 0 else np.inf for k in range(1, K + 1)]
    print(f"{nm}: |c_k| at k = 0, 5, 10, 20, 30, {K}: " + " ".join(f"{nrm[k]:.2e}" for k in (0, 5, 10, 20, 30, K) if k <= K)
          + f";  |c_k|^(-1/k) at k = 10, 20, 30, {K}: " + " ".join(f"{est[k - 1]:.3f}" for k in (10, 20, 30, K) if k <= K)
          + f";  ratio |c_k/c_k+1| at k = {K-10}..{K-1}: " + " ".join(f"{nrm[k] / nrm[k + 1]:.3f}" for k in range(K - 10, K, 3)))
