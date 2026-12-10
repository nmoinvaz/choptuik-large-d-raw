"""#1153 node-halving (c): per-block residual of the seeds with the node at x0/2 against the originals. No solve."""
import numpy as np
M = 384
def blk(F, b): return F[b * 4 * M:(b + 1) * 4 * M].reshape(4, M)
def row(tag, F, bs):
    out = []
    for b, nm in bs:
        x = blk(F, b)
        out.append(f"{nm}: max {np.abs(x).max():.2e} (theta {int(np.abs(x).max(axis=0).argmax())}), idx18 {np.abs(x[:, 18]).max():.2e}")
    print(f"{tag:30s} " + " | ".join(out))
orig = {"3.0155": "seedjumps/sj_D3.0155_M384_F.npz", "3.016": "diag3016/diag384w4_D3.0160_M384_F.npz", "3.028": "lift3028/S3seed_D3.0280_M384_F.npz"}
for D, p in orig.items():
    z = np.load(p); row(f"original seed {D}", z["Fh"] + z["Fl"], [(0, "block 0 (series at x0)")])
for D, d in (("3.028", "3.0280"), ("3.016", "3.0160"), ("3.0155", "3.0155")):
    z = np.load(f"nh/res/nh_seed384_D{d}_D{d}_M384_F.npz"); F = z["Fh"] + z["Fl"]
    row(f"node at x0/2, {D}", F, [(0, "block 0 (series at x0/2)"), (1, "block 1 (x0/2 -> x0)"), (2, "block 2 (x0 -> 2x0)")])
for tag in ("mut", "nh10"):
    z = np.load(f"nh/res/{tag}_seed384_D3.0155_D3.0155_M384_F.npz"); F = z["Fh"] + z["Fl"]
    row(f"{tag}, 3.0155", F, [(0, "block 0"), (1, "block 1")])
