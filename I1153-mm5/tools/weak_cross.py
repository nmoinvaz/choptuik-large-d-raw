"""Overlap of the weak directions of two M. python weak_cross.py BIG_X.npz SMALL_X.npz [OUT.json]    (the *_X.npz files weak_dir.py writes)
Each field block of a BIG vector is cut to the harmonics k < M_small (the band-limited function, evaluated on the small grid; Delta kept), and the matrix of
overlaps <x_i, y_j> / (|cut x_i| |y_j|) with the small M's vectors is printed, with the norm the cut retains. Control: a vector cut from a vector that already lives at M_small
(SMALL's y_j embedded in BIG by the same band-limited map, then cut back) must return itself, overlap 1 (--mutate shifts one harmonic and must fail)."""
import json, sys
import numpy as np

PAR = lambda K: ["odd", "even"] + ["odd", "odd", "even", "even"] * K + ["odd", "even"]

def resample(v, Mo, Mn, K, shift=0):
    out = []
    for j, p in enumerate(PAR(K)):
        f = v[j * Mo:(j + 1) * Mo]
        full = np.r_[f, -f] if p == "odd" else np.r_[f, f]
        c = np.fft.rfft(full)
        c = c * (2 * Mn / (2 * Mo))
        if Mn > Mo:
            c[Mo] *= 0.5                    # the old Nyquist coefficient counts once on its grid, twice as an interior harmonic of the new one
        c = np.r_[c, np.zeros(max(0, Mn + 1 - len(c)))][:Mn + 1]
        if Mn < Mo:
            c[Mn] *= 2                      # an interior harmonic aliases onto the new Nyquist with weight 2
        if shift and j == 0:
            c = np.roll(c, shift)
        out.append(np.fft.irfft(c, n=2 * Mn)[:Mn])
    return np.r_[np.concatenate(out), v[-1]]

a, b = np.load(sys.argv[1]), np.load(sys.argv[2])
MA, MB, K = int(a["M"]), int(b["M"]), int(a["K"])
assert MA > MB and K == int(b["K"])
XA, XB = a["X"], b["X"]
mut = "--mutate" in sys.argv
cut = np.array([resample(XA[:, j], MA, MB, K) for j in range(XA.shape[1])]).T
ret = np.linalg.norm(cut[:-1], axis=0) / np.linalg.norm(XA[:-1], axis=0)
ov = (cut / np.linalg.norm(cut, axis=0)).T @ (XB / np.linalg.norm(XB, axis=0))
print(f"M {MA} weak vectors cut to M {MB}: norm retained (without Delta) {np.array2string(ret, precision=4)}")
print("overlap |<cut x_i, y_j>| (rows: the big M's x_i, columns: the small M's y_j)\n" + np.array2string(np.abs(ov), precision=4))
print("sigma big:", np.array2string(a["sigma_exact"], precision=3), " sigma small:", np.array2string(b["sigma_exact"], precision=3))
# control: the small M's vectors embedded in the big grid and cut back must be themselves
emb = np.array([resample(XB[:, j], MB, MA, K) for j in range(XB.shape[1])]).T
back = np.array([resample(emb[:, j], MA, MB, K, shift=1 if mut else 0) for j in range(emb.shape[1])]).T
d = float(np.abs(back - XB).max() / np.abs(XB).max())
ok = d < 1e-9
print(f"control: embed M {MB} -> {MA} and cut back: max |diff| / max|y| {d:.2e} ({'ok' if ok else 'FAIL'})")
if len(sys.argv) > 3 and not sys.argv[3].startswith("--"):
    json.dump(dict(MA=MA, MB=MB, retained=ret.tolist(), overlap=np.abs(ov).tolist(), sigma_big=a["sigma_exact"].tolist(), sigma_small=b["sigma_exact"].tolist(), control=d), open(sys.argv[3], "w"), indent=1)
sys.exit(0 if ok else 1)
