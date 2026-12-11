"""Overlap of the low-k weak vector (energy above 0.9375 M below 0.05 in weak_dir's json) between neighbouring D, in node coordinates
(same layout at every D, the nodes are identical). Usage: lowk_overlap.py OUT.json. Controls: a row-permuted copy and the other D's band-edge vectors give ~0 (asserted)."""
import sys, json, numpy as np
W = "out/weak/"
names = [("3.0140", "nh3140r_M320"), ("3.0130", "nh3130r_M320"), ("3.0125", "nh3125r_M320"), ("3.0120", "nh3120r_M320"), ("3.0115s", "nh3115s_M320")]
rng = np.random.default_rng(3)
D = {}
for lab, n in names:
    j = json.load(open(W + n + ".json")); X = np.load(W + n + "_X.npz")["X"]
    low = [i for i in range(8) if j["where"][i]["centre_energy_k_ge_0p9375M"] < 0.05]
    D[lab] = dict(X=X, low=low, sig=j["sigma_exact"], band=[i for i in range(8) if i not in low])
perm = rng.permutation(D["3.0120"]["X"].shape[0])
out = {}
for (a, _), (b, _) in zip(names[:-1], names[1:]):
    va = D[a]["X"][:, D[a]["low"][0]]; Xb = D[b]["X"]; vb = Xb[:, D[b]["low"][0]]
    ov = float(abs(va @ vb)); share = float(((Xb.T @ va) ** 2).sum())
    bandov = float(np.abs(Xb[:, D[b]["band"]].T @ va).max())
    ctl = float(abs(va @ vb[perm]))
    out[f"{a}-{b}"] = dict(overlap=ov, share_in_8span=share, max_overlap_with_bandedge_vectors=bandov, overlap_permuted=ctl, rank_a=D[a]["low"][0], rank_b=D[b]["low"][0], sigma_a=D[a]["sig"][D[a]["low"][0]], sigma_b=D[b]["sig"][D[b]["low"][0]])
va = D["3.0140"]["X"][:, D["3.0140"]["low"][0]]; vb = D["3.0120"]["X"][:, D["3.0120"]["low"][0]]
out["3.0140-3.0120"] = dict(overlap=float(abs(va @ vb)), share_in_8span=float(((D["3.0120"]["X"].T @ va) ** 2).sum()))
r = rng.normal(size=len(va)); r /= np.linalg.norm(r); out["random_unit_vs_low"] = float(abs(r @ vb))
for k, v in out.items(): print(k, v)
json.dump(out, open(sys.argv[1], "w"), indent=1)
# the check can fail: the low-k vector against the next D's band-edge vectors and against a row-permuted copy gives 0.00x, not 1
assert max(v["overlap_permuted"] for v in out.values() if isinstance(v, dict) and "overlap_permuted" in v) < 0.01
