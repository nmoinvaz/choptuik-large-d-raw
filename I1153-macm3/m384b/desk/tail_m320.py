"""#1153: theta-spectrum tails of stored M 320 states (see desk/predict_tail_m320.md). Usage: tail_m320.py HP_DIR RAW_DH610 > out"""
import json, os, sys
import numpy as np
sys.path.insert(0, sys.argv[1])
from near_null import harmonics
R = sys.argv[2]
S = [(3.028, "march/mq_D3.0280_M320.npz"), (3.024, "march/mq_D3.0240_M320.npz"), (3.022, "march/mq_D3.0220_M320.npz"),
     (3.020, "march/mqf_D3.0200_M320.npz"), (3.019, "m319/m319_D3.0190_M320.npz"), (3.018, "m318b/m318b_D3.0180_M320.npz"),
     (3.017, "m317/D3.017/m317_D3.0170_M320.npz"), (3.016, "m317/D3.016/m317_D3.0160_M320.npz"),
     (3.0155, "m317/D3.0155/m317_D3.0155_M320.npz")]
TH = {"idx18@384": np.pi * 18 / 384, "idx21@512": np.pi * 21 / 512}
SIG = 5.0


def spectrum(f, par):
    h = harmonics(f, par)
    return np.array(list(h.keys())), np.array(list(h.values()))


PAR = {"centre p1": 1, "centre c0": 0, "node0 p": 1, "node0 m": 1, "node0 a": 0, "node0 c": 0}   # checked: the other class's tail is 1e3 to 1e4 times larger


def tails(f, M, par):
    """tail of the right parity class, and the wrong class's tail (control: it must be at least 10 times larger)"""
    k, c = spectrum(f, par)
    top = c[k > 0.9 * M].max() / c.max()
    kw, cw = spectrum(f, 1 - par)
    other = cw[kw > 0.9 * M].max() / cw.max()
    env = np.maximum.accumulate(c[::-1])[::-1] / c.max()   # max over k' >= k
    kk = lambda thr: int(k[np.argmax(env < thr)]) if (env < thr).any() else M - 1  # noqa: E731
    return par, other, top, kk(1e-10), kk(1e-14)


def local(f, M, th0, par):
    """windowed tail on the 2 pi-periodic extension (f on theta_j = pi j / M, f(theta + pi) = (-1)^par f(theta))"""
    th = np.pi * np.arange(2 * M) / M
    g = np.concatenate([f, (-1) ** par * f])
    d = (th - th0 + np.pi) % (2 * np.pi) - np.pi
    g = g * np.exp(-0.5 * (d / (SIG * np.pi / M)) ** 2)
    n = np.arange(M)
    c = np.abs(np.fft.rfft(g)[:M]) / (2 * M)
    return c[n > 0.9 * M].max() / c.max()


print("D | field | parity | tail (k>0.9M, rel. max all k) | wrong-class tail | abs tail | tail rel. max k>=1 | local idx18 | local idx21 | k10 | k14 | max|c| | wrong/right")
for D, rel in S:
    a = np.load(os.path.join(R, rel), allow_pickle=True)
    meta = json.loads(str(a["meta"])); M, K = int(meta["M"]), len(meta["nodes"])
    z = np.asarray(a["zh"]) + np.asarray(a["zl"])
    assert M == 320 and abs(meta["D"] - D) < 1e-9, (meta["D"], D, M)
    fields = {"centre p1": z[0:M], "centre c0": z[M:2 * M]}
    for j, nm in enumerate("pmac"):
        fields[f"node0 {nm}"] = z[2 * M + j * M: 2 * M + (j + 1) * M]
    for nm, f in fields.items():
        par = PAR[nm]
        top, other, k10, k14 = tails(f, M, par)[2:] if False else (lambda r: (r[2], r[1], r[3], r[4]))(tails(f, M, par))
        flag = "" if other > 10 * top else " CONTROL FIRED (wrong class under 10x the right one)"
        l18, l21 = (local(f, M, TH[t], par) for t in TH)
        k_, c = spectrum(f, par)
        ab = c[k_ > 0.9 * M].max(); r1 = ab / c[k_ >= 1].max()
        print(f"{D} | {nm} | {par} | {top:.3e} | {other:.2e} | {ab:.3e} | {r1:.3e} | {l18:.3e} | {l21:.3e} | {k10} | {k14} | {c.max():.3e} | ratio {other / top:.1f}{flag}")
