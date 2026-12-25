"""p1's harmonics of the guess from D 45, 47, 50 against the stored D 46 state"""
import json, numpy as np
def p1(path):
    z = np.load(path); m = json.loads(str(z["meta"])); M = m["M"]
    v = z["zh"] + z["zl"]
    return m["D"], v[:M], M
S = {D: p1(f"known/D{D}.npz") for D in (45, 46, 47, 50)}
M = S[46][2]
t = {D: 1 / (D - 2) for D in S}
def harm(v):
    th = np.pi * np.arange(M) / M
    return np.array([2 / M * np.sum(v * np.exp(-1j * k * th)) for k in range(1, M, 2)])
H = {D: harm(S[D][1] * np.sqrt(S[D][0] - 2)) for D in S}
g = sum(H[a] * np.prod([(t[46] - t[b]) / (t[a] - t[b]) for b in (45, 47, 50) if b != a]) for a in (45, 47, 50))
for i, k in enumerate(range(1, M, 2)):
    print(f"harmonic {k:2d} size {abs(H[46][i]):.3e}  guess - stored {abs(g[i] - H[46][i]):.2e}  relative {abs(g[i] - H[46][i]) / abs(H[46][i]):.1e}")
