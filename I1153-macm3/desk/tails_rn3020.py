# block-0 spectral tails of dh610's re-noded M 320 states at D 3.028 ... 3.020 (raw I1153-dh610/march); same measure as tails_rn.py
import numpy as np, json
R = "/Users/nathan/Source/choptuik-large-d-raw-push/I1153-dh610/march/"
M = 320
KS = (193, 241, 289, 313)
FILES = {"3.0280": "mq_D3.0280_M320.npz", "3.0260": "mq_D3.0260_M320.npz", "3.0240": "mq_D3.0240_M320.npz",
         "3.0220": "mq_D3.0220_M320.npz", "3.0200": "mqf_D3.0200_M320.npz"}
res = {}
for D, fn in FILES.items():
    a = np.load(R + fn, allow_pickle=True)
    zh = np.asarray(a["zh"]); m = json.loads(str(a["meta"])); K = len(m["nodes"])
    assert len(zh) == 4 * (K + 1) * M + 1, (D, len(zh), K)
    f = zh[0:M]; full = np.r_[f, -f]
    c = np.abs(np.fft.rfft(full)) / (2 * M)
    res[D] = [c[k] for k in KS]
    print(D, fn, "K", K, "steps", len(m["segs"]), "|c_k| k=%s:" % (KS,), ["%.2e" % x for x in res[D]])
Ds = list(res)
for a, b in zip(Ds, Ds[1:]) :
    print("ratio per 0.002 %s -> %s:" % (a, b), ["%.3f" % (y / x) for x, y in zip(res[a], res[b])])
for a, b in (("3.0280", "3.0240"), ("3.0240", "3.0200")):
    print("ratio per 0.004 %s -> %s:" % (a, b), ["%.3f" % (y / x) for x, y in zip(res[a], res[b])])
