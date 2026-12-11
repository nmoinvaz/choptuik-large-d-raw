"""Delta component, k profile, fields and nodes of the weak vectors v_1..v_4 of a weak_dir run, and the Delta change of the f64 step along their span.
Usage: weak_delta.py NAME [NAME ...] [--w 4] [--mutate]   (NAME = out/weak/NAME_X.npz and NAME.json; --mutate swaps the vectors for random unit vectors, which must change every row of the table)
Layout of z: [centre 2M][K node blocks of 4M][horizon 2M][Delta]; block parity odd, even, then (odd, odd, even, even) per node, then odd, even."""
import sys, json, numpy as np
A = sys.argv[1:]; w = int(A[A.index("--w") + 1]) if "--w" in A else 4; mut = "--mutate" in A
names = [a for a in A if not a.startswith("--") and not a.isdigit()]
bins = [0, 0.5, 0.75, 0.875, 0.9375, 0.97, 1.01]
def amps(v, odd):
    full = np.r_[v, -v] if odd else np.r_[v, v]
    return np.abs(np.fft.rfft(full)) / len(full)
rng = np.random.default_rng(5)
out = {}
for nm in names:
    Z = np.load(f"out/weak/{nm}_X.npz"); X = Z["X"].copy(); dz = Z["dz"]; M = int(Z["M"]); K = int(Z["K"]); n = X.shape[0]
    if mut:
        X = rng.normal(size=X.shape); X /= np.linalg.norm(X, axis=0)
    nb = 4 * (K + 1); par = ["odd", "even"] + ["odd", "odd", "even", "even"] * K + ["odd", "even"]
    rows = []
    for j in range(w):
        x = X[:, j]; e = x * x
        E = np.zeros(M + 1)
        for b in (0, 1): E += amps(x[b * M:(b + 1) * M], par[b] == "odd") ** 2
        E /= E.sum() if E.sum() > 0 else 1
        kk = np.arange(M + 1) / M
        hist = [float(E[(kk >= lo) & (kk < hi)].sum()) for lo, hi in zip(bins[:-1], bins[1:])]
        blk = np.array([e[b * M:(b + 1) * M].sum() for b in range(nb)])
        node = [float(blk[2 + 4 * i:6 + 4 * i].sum()) for i in range(K)]
        comp = [float(sum(blk[2 + 4 * i + c] for i in range(K))) for c in range(4)]
        top = sorted(range(nb), key=lambda b: -blk[b])[:3]
        rows.append(dict(j=j + 1, Delta=float(x[-1]), centre_odd=float(blk[0]), centre_even=float(blk[1]), nodes_total=float(sum(node)), horizon=float(blk[-2] + blk[-1]),
                         k_hist=dict(zip([f"{lo}-{hi}" for lo, hi in zip(bins[:-1], bins[1:])], hist)), k_top=[int(k) for k in np.argsort(E)[::-1][:4]],
                         node_share=node, node_comp_share=comp, top_blocks=[(("centre" if b < 2 else "horizon" if b >= nb - 2 else f"node {(b - 2) // 4} comp {(b - 2) % 4}"), par[b], float(blk[b])) for b in top]))
    a = np.array([dz @ X[:, j] for j in range(w)]); xd = X[-1, :w]
    s = float((a * xd).sum()); bound = float(np.abs(a * xd).sum())
    out[nm] = dict(M=M, rows=rows, dz_delta=float(dz[-1]), dz_norm=float(np.linalg.norm(dz)), span_dz_delta=s, span_dz_delta_bound=bound, span_over_full=s / dz[-1] if dz[-1] else None,
                   bound_over_full=bound / abs(dz[-1]), sum_x_delta_sq=float((xd ** 2).sum()), dz_dot_x=list(map(float, a)))
    print(f"== {nm} (M {M})" + (" MUTATED" if mut else ""))
    for r in rows:
        print(f"  v{r['j']}: Delta {r['Delta']:.2e}  centre odd {r['centre_odd']:.7f} even {r['centre_even']:.1e} nodes {r['nodes_total']:.2e} horizon {r['horizon']:.1e}  k/M hist " + " ".join(f"{v:.2f}" for v in r["k_hist"].values()) + f"  top k {r['k_top']}  top blocks {[(b[0], b[1], f'{b[2]:.1e}') for b in r['top_blocks']]}")
    o = out[nm]
    print(f"  dz.x_j [{' '.join(f'{v:.2e}' for v in a)}]; dz[Delta] {o['dz_delta']:.3e}; span part sum (dz.x_j) x_j[Delta] {s:.3e} (bound sum |.| {bound:.3e}); span/full {o['span_over_full']:.3e}, bound/full {o['bound_over_full']:.3e}; |dz| {o['dz_norm']:.3e}; sum x_j[Delta]^2 {o['sum_x_delta_sq']:.2e}")
json.dump(out, open("out/weak/weak_delta" + ("_mutated" if mut else "") + ".json", "w"), indent=1)
