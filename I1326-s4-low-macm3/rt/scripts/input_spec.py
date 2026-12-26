"""input_spec.py A.npz: the theta spectrum of each field of the converter's input, per unit of its size."""
import json
import sys
import numpy as np

d = np.load(sys.argv[1], allow_pickle=True)
meta, z = json.loads(str(d["meta"])), d["zh"]
M, K = meta["M"], len(meta["nodes"])
rows = [("p1", z[:M], True), ("c0", z[M:2 * M], False)]
for i, x in enumerate(meta["nodes"]):
    p, m, a, c = z[2 * M + 4 * M * i:2 * M + 4 * M * (i + 1)].reshape(4, M)
    rows += [(f"p {x}", p, True), (f"a {x}", a, False), (f"c {x}", c, False)]
rows += [("mh", z[-1 - 2 * M:-1 - M], True), ("ah", z[-1 - M:-1], False)]
ns = [9, 19, 29, 39, 49, 57, 65, 81, 121, M - 1]
print(f"M {M}: largest amplitude of theta frequency near n, over the size")
print("          " + " ".join(f"n{n:<6d}" for n in ns))
for name, v, odd in rows:
    f = np.fft.fft(v * (np.exp(-1j * np.pi * np.arange(M) / M) if odd else 1)) / M
    k = np.fft.fftfreq(M, 1 / M)
    freq = np.abs(2 * k + (1 if odd else 0))
    print(f"{name:9s} " + " ".join(f"{(np.abs(f[(freq > n - 8) & (freq <= n)]).max() if ((freq > n - 8) & (freq <= n)).any() else 0) / np.abs(v).max():.1e}" for n in ns))
