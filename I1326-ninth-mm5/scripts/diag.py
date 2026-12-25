"""diag.py STATE.npz: where |R| sits, and how much of it each small singular direction holds"""
import sys, numpy as np
from conv_fast import ConvF
z = np.load(sys.argv[1]); s = ConvF(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); x = z["x"]; R, J = s.res(x, True)
T = R[:-1].reshape(2, s.J + 1, s.K, 2)
print("|R| %.2e  gauge %.1e" % (np.linalg.norm(R), R[-1]))
print("by harmonic ", " ".join("%.0e" % np.linalg.norm(T[:, :, k]) for k in range(s.K)))
print("by power/10 ", " ".join("%.0e" % np.linalg.norm(T[:, j:j + 10]) for j in range(0, s.J + 1, 10)))
D = np.linalg.norm(J, axis=0); D = np.maximum(D, 1e-8 * D.max()); U, sv, Vt = np.linalg.svd(J / D); c = U.T @ R; d = -(c / sv)
for i in range(1, 9): print(f"sv {sv[-i]:.2e}  u.R {c[-i]:+.2e}  step {d[-i]:+.2e}")
print("R outside the 2 / 4 / 8 smallest: " + " ".join("%.1e" % np.linalg.norm(c[:-k]) for k in (2, 4, 8)))
