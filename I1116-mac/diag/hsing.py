# Sign/phase pattern of the background's horizon-series coefficients at fixed tau: where is the nearest singularity?
import sys, json, numpy as np
sys.path.insert(0, "/Users/nathan/Source/choptuik-i1116/solver/matter"); sys.path.insert(0, "/Users/nathan/Source/choptuik-i1116/solver")
from dss_ell import DSSEll, NODES_STD
rec, st, D, K = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
r = [json.loads(l) for l in open(rec) if l.strip() and json.loads(l).get("D") == D][-1]
z = np.load(st)
S = DSSEll(kc=r["kc"], nodes=NODES_STD, n=D - 2, ell=1, Delta_ref=z[-1], Ks=K, u0=r["u0"], rk=r.get("rk", 1))
f = S.fields(z); om = np.array([2 * np.pi / f["Delta"]])
with np.errstate(all="ignore"):
    P, M, A, C, Q = S.ssh_series(f["mS"][None], f["aS"][None], f["qS"][None], om)
N = S.N
for nm, X in (("c", C), ("a", A), ("p", P)):
    X = np.array([X[k][0] for k in range(K + 1)])           # (K+1, N)
    # per tau: ratio estimate of the singularity u* from c_k/c_{k+1} (Domb-Sykes-like), at k = K-6..K-1
    for j in range(0, N, N // 6):
        rat = X[K - 8:K, j] / X[K - 7:K + 1, j]
        sg = "".join("+" if v > 0 else "-" for v in X[K - 12:K + 1, j])
        print(f"{nm} tau_j {j:3d}: c_k/c_k+1 at k = {K-8}..{K-1}: " + " ".join(f"{v:+.3f}" for v in rat) + f"  signs k = {K-12}..{K}: {sg}")
    # radius from the tau-sup norm, and from the Fourier modes of the k-th coefficient
    nrm = np.max(np.abs(X), axis=1)
    print(f"{nm}: sup-norm |c_k|^(-1/k) at k = {K//2}, {K}: {nrm[K//2] ** (-2.0 / K):.4f} {nrm[K] ** (-1.0 / K):.4f}")
