"""#1153 H5 extras (not ordered; desk, no solve): (a) does the cut at kcut = M (the Nyquist of the even fields) reproduce the M 320 state,
(b) harmonic content of 1/c0 and of p_2 per D, from the M 320 hi-part series (the source of the seed)."""
import os, pickle, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import series_pieces as sp, h5_pieces as h

zr, lr, mr = sp.load_state(sp.CASES[3.028][1]); K = len(mr["nodes"])
for kc in (319, 320):
    zc = h.cut_state(zr, 320, K, kc)
    d = np.abs(zc - zr).max(); j = int(np.argmax(np.abs(zc - zr)))
    print(f"cut at {kc}: max |cut - state| {d:.2e}, in field block {j // 320} (0 p1, 1 c0, 2.. nodes p m a c) -> {'PASS' if d < 1e-16 else 'FAIL'}")
st = pickle.load(open("desk/series_pieces_state.pkl", "rb"))
def spec(f, even, kk):
    M = len(f); full = np.r_[f, f] if even else np.r_[f, -f]
    c = np.abs(np.fft.rfft(full)) / (2 * M)
    return [c[k] for k in kk]
print("harmonic magnitude of the M 320 fields (hi parts) at k = 100, 200, 280, 310, 319, 320, and of 1/c0 on a 16384 point refinement")
for D, (rs, rr) in st.items():
    c0 = rr["S"][0, 3]; p2 = rr["S"][2, 0]
    M = 320
    full = np.r_[c0, c0]; c = np.fft.rfft(full); fine = np.zeros(8193, complex); fine[:len(c)] = c
    g = np.fft.irfft(fine, 16384) * (16384 / (2 * M))
    inv = np.fft.rfft(1.0 / g) / 16384
    kk = (100, 200, 280, 310, 319, 320)
    print(f"D {D}: min c0 {c0.min():.4e}, c0 harmonics " + " ".join(f"{v:.1e}" for v in spec(c0, True, kk)) + " | 1/c0 harmonics " + " ".join(f"{abs(inv[k]):.1e}" for k in kk)
          + " | p_2 harmonics (odd class, k odd) " + " ".join(f"{v:.1e}" for v in spec(p2, False, (99, 199, 279, 309, 319))))
