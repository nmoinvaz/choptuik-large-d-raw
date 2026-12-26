"""clean_input.py IN.A.npz OUT.A.npz [TOL]: drop each input field's theta noise tail: every frequency above the last one
whose amplitude reaches TOL (1e-11) times the field's size."""
import json
import sys
import numpy as np

tol = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-11
d = dict(np.load(sys.argv[1], allow_pickle=True))
meta, z = json.loads(str(d["meta"])), d["zh"].copy()
M, K = meta["M"], len(meta["nodes"])
blocks = [(0, True), (M, False)]
for i in range(K):
    blocks += [(2 * M + 4 * M * i + M * j, j < 2) for j in range(4)]
blocks += [(len(z) - 1 - 2 * M, True), (len(z) - 1 - M, False)]
cuts, moved = [], 0.0
for at, odd in blocks:
    v = z[at:at + M]
    w = np.exp(-1j * np.pi * np.arange(M) / M) if odd else 1
    f = np.fft.fft(v * w)
    freq = np.abs(2 * np.fft.fftfreq(M, 1 / M) + (1 if odd else 0))
    size = np.abs(v).max()
    cut = freq[np.abs(f) / M > tol * size].max()
    f[freq > cut] = 0
    new = np.real(np.fft.ifft(f) / w)
    moved = max(moved, np.abs(new - v).max() / size)
    cuts.append(int(cut))
    z[at:at + M] = new
assert not np.any(d["zl"])
d["zh"] = z
np.savez(sys.argv[2], **d)
print(f"M {M}: frequencies kept {min(cuts)} to {max(cuts)}; largest change {moved:.1e} of a field's size")
