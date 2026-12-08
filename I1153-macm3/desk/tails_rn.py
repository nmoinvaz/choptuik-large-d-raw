# block-0 spectral tails of dh610's re-noded M 320 states at D 3.028, 3.026, 3.024 (raw I1153-dh610/march); same measure as tails.py
import numpy as np, json, sys
R = "/Users/nathan/Source/choptuik-large-d-raw-push/I1153-dh610/march/"
M = 320
KS = (193, 241, 289, 313)
res = {}
for D in ("3.0280", "3.0260", "3.0240"):
    a = np.load(R + f"mq_D{D}_M320.npz", allow_pickle=True)
    zh = np.asarray(a["zh"]); m = json.loads(str(a["meta"])); K = len(m["nodes"])
    assert len(zh) == 4 * (K + 1) * M + 1, (D, len(zh), K)
    f = zh[0:M]; full = np.r_[f, -f]                 # block 0 is odd about theta -> theta + pi
    c = np.abs(np.fft.rfft(full)) / (2 * M)
    res[D] = [c[k] for k in KS]
    print(D, "K", K, "steps", len(m["segs"]), "|c_k| k=%s:" % (KS,), ["%.2e" % x for x in res[D]])
for a, b in (("3.0280", "3.0260"), ("3.0260", "3.0240"), ("3.0280", "3.0240")):
    print("ratio %s -> %s:" % (a, b), ["%.2f" % (y / x) for x, y in zip(res[a], res[b])])
