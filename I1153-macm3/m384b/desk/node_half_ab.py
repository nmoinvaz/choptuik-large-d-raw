"""#1153 node-halving, parts (a) and (b): M 320 states' centre-series truncation at t and t/2. No solve. Usage: node_half_ab.py (from I1153-macm3/m384b)"""
import json, os, sys
import numpy as np
sys.path.insert(0, "desk")
import series_pieces as sp

DH = sp.DH
FILES = {3.028: "march/mq_D3.0280_M320.npz", 3.024: "march/mq_D3.0240_M320.npz", 3.020: "march/mqf_D3.0200_M320.npz",
         3.018: "m318b/m318b_D3.0180_M320.npz", 3.017: "m317/D3.017/m317_D3.0170_M320.npz",
         3.016: "m317/D3.016/m317_D3.0160_M320.npz", 3.0155: "m317/D3.0155/m317_D3.0155_M320.npz"}
FN = ["p", "m", "a", "c"]


def horner(S, t):
    v = np.zeros(S.shape[1:])
    for k in range(S.shape[0] - 1, -1, -1):
        v = v * t + S[k]
    return v


def stats(S, t):
    K = S.shape[0] - 1
    pw = t ** np.arange(K + 1)
    T = np.abs(S) * pw[:, None, None]
    tot = np.abs(horner(S, t))
    rel = T[K] / tot
    reln = T[K] / tot.max(axis=1, keepdims=True)
    i = np.unravel_index(np.argmax(rel), rel.shape)  # (field, theta)
    f, j = i
    env = lambda lo, hi: T[lo:hi + 1, f, j].max()
    ratio = (env(K - 9, K) / env(K - 19, K - 10)) ** 0.1 if env(K - 19, K - 10) > 0 else float("nan")
    # envelope ratio over all points: max over theta of the same quantity per (field, theta), then the largest
    e1 = T[K - 9:K + 1].max(axis=0); e0 = T[K - 19:K - 9].max(axis=0)
    rall = (e1 / np.where(e0 > 0, e0, np.nan)) ** 0.1
    kmax = int(np.argmax(T[:, f, j]))
    return dict(tail=float(rel.max()), field=FN[f], theta=int(j), tail_n=float(reln.max()), ratio=float(ratio),
                ratio_med=float(np.nanmedian(rall)), ratio_max=float(np.nanmax(rall)), term_kmax=kmax,
                maxsum=float(tot.max()), tail_abs=float(T[K].max()))


def control_planted():
    rho, K = 1.7, 100
    S = np.zeros((K + 1, 4, 3)); S[:, :, :] = (1.0 / rho) ** np.arange(K + 1)[:, None, None]
    t = 1.2861
    r = stats(S, t)["ratio"]
    good = abs(r - t / rho) < 1e-6
    S2 = S * (1.0 / 2) ** np.arange(K + 1)[:, None, None]  # mutation: rho x 2
    bad = abs(stats(S2, t)["ratio"] - t / rho) > 0.1
    print(f"C-b planted ratio {r:.8f} vs t/rho {t/rho:.8f} {'PASS' if good else 'FAIL'}; mutated rho x 2 differs {'PASS' if bad else 'FAIL'}")
    return good and bad


if __name__ == "__main__":
    ok = control_planted()
    import mpmath as mp
    mp.mp.dps = 40
    rows = {}
    for D, rel in FILES.items():
        zh, zl, meta = sp.load_state(DH + rel)
        M = int(meta["M"])
        h, l, sig = sp.series(zh, zl, meta)
        S = h + l
        t = meta["nodes"][0] / sig
        # C-a
        st = horner(S, t) - (zh[2 * M:6 * M] + zl[2 * M:6 * M]).reshape(4, M)
        ca = float(np.abs(st).max())
        # C-c
        j = 7
        d = max(abs(float(sum(mp.mpf(float(S[k, 3, j])) * mp.mpf(t / 2) ** k for k in range(S.shape[0])) - horner(S, t / 2)[3, j])) / abs(float(horner(S, t / 2)[3, j])), 0)
        a = stats(S, t); b = stats(S, t / 2)
        rows[D] = dict(kc=S.shape[0] - 1, t=float(t), sig=float(sig), Ca=ca, Cc=d, x0=a, half=b, file=rel)
        print(f"{D}: t {t:.4f} C-a {ca:.1e} C-c {d:.1e}\n   x0  : tail {a['tail']:.2e} ({a['field']} theta {a['theta']}) tail_n {a['tail_n']:.2e} ratio {a['ratio']:.4f} (med {a['ratio_med']:.4f}, max {a['ratio_max']:.4f}) kmax {a['term_kmax']}\n"
              f"   x0/2: tail {b['tail']:.2e} ({b['field']} theta {b['theta']}) tail_n {b['tail_n']:.2e} ratio {b['ratio']:.4f} (med {b['ratio_med']:.4f}, max {b['ratio_max']:.4f}) kmax {b['term_kmax']}  half/x0 ratio {b['ratio']/a['ratio']:.3f}", flush=True)
    json.dump(rows, open("desk/node_half_ab.json", "w"), indent=1)
    print("controls", "PASS" if ok and all(r["Ca"] < 1e-9 and r["Cc"] < 1e-11 for r in rows.values()) else "FAIL")
