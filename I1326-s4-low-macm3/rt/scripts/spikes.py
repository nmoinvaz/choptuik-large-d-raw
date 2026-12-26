"""spikes.py CON.npz: the part above harmonic 60 of omega_3^+ (quotient), of the constraint's value and of omega_1, and where."""
import sys
import numpy as np
z = np.load(sys.argv[1])
def hi(v):
    f = np.fft.rfft(v)
    f[:61] = 0
    return np.fft.irfft(f, len(v))
print("xi    quotient o3+            constraint o3+          omega_1      (largest part above harmonic 60, at t/2pi)")
for xi in z.files:
    th, x, d, p3, diff, fac, w1 = z[xi]
    N = len(p3)
    row = []
    for v in (p3, p3 + diff, w1):
        h = np.abs(hi(v))
        row.append(f"{h.max():.1e} at {h.argmax() / N:.3f} (c-x {d[h.argmax()]:.3f})")
    print(f"{xi:<5} " + "   ".join(row))
