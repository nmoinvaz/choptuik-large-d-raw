"""#1153 H5 extras: size of the series terms |field_k sigma^k| (x0/sigma)^k at theta idx 18 (seed) and M 320 idx 15, field max, by order,
for the seed and the M 320 hi-part state, and the last order K kept."""
import pickle
import numpy as np
st = pickle.load(open("desk/series_pieces_state.pkl", "rb"))
for D, (rs, rr) in st.items():
    t = abs(rs["x0"]); K = rs["S"].shape[0]
    ks = [3, 6, 10, 15, 20, 30, 40, 60, 80, 100]
    ks = [k for k in ks if k < K]
    ts = np.abs(rs["S"][:, :, 18]).max(1) * t ** np.arange(K)
    tr = np.abs(rr["S"][:, :, 15]).max(1) * t ** np.arange(K)
    dd = np.abs(rs["S"][:, :, 18] - rr["S"][:, :, 15]).max(1) * t ** np.arange(K)
    print(f"D {D}: K {K} orders kept, t = x0/sigma = {t:.4f}")
    print("  order      " + " ".join(f"{k:8d}" for k in ks))
    print("  seed term  " + " ".join(f"{ts[k]:8.1e}" for k in ks))
    print("  M320 term  " + " ".join(f"{tr[k]:8.1e}" for k in ks))
    print("  difference " + " ".join(f"{dd[k]:8.1e}" for k in ks))
    # geometric growth rate of the term envelope between order 40 and K-1 (seed), a radius estimate: ratio of successive term maxima over 10 orders
    for lab, a in (("seed", ts), ("M320", tr), ("diff", dd)):
        lo, hi = 40, K - 1
        if hi > lo and a[lo] > 0 and a[hi] > 0:
            print(f"  {lab}: envelope growth per order between {lo} and {hi}: {(a[hi] / a[lo]) ** (1.0 / (hi - lo)):.4f}")
