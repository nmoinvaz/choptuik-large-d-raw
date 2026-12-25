"""prof.py NAME=STATE.npz...: distances between states' profiles at one gauge (all carry Y_(0,1) = -i |Y_(0,1)|): the center profile y(theta) and both fields
on v in [0, 0.5], each as ||a - b|| / ||b||; then |R| against the ulp floor |J (one ulp of each entry)| of each state"""
import sys
import numpy as np
from conv_v import ConvV
st = {}
for spec in sys.argv[1:]:
    k, p = spec.split("=", 1); z = np.load(p); st[k] = (ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])), z["x"])
th = np.linspace(0, 2 * np.pi, 256, endpoint=False); v = np.linspace(0, 0.5, 26)
def fields(s, x):
    Y, Z, w = s.unpack(x); mu = 2 * np.arange(s.K) + 1; E = np.exp(1j * np.outer(th, mu)); P = v[:, None] ** np.arange(s.J + 1)
    f = [2 * np.real(P @ F[:, s.o[s.p]] @ E.T) for F in (Y, Z)]; return f[0][0], np.stack(f)
F = {k: fields(*st[k]) for k in st}
for k, (s, x) in st.items():
    R, Jm = s.res(x, True); floor = np.linalg.norm(np.abs(Jm) @ np.abs(np.spacing(x))); c = s.unpack(x)[0][0, s.o[s.p][0]]
    print(f"{k}: M {s.M} J {s.J} D {2 + 1 / s.e:.6g} |R| {np.linalg.norm(R):.2e} ulp floor {floor:.2e} ({np.linalg.norm(R) / floor:.2f} of it)  arg Y01 / pi {np.angle(c) / np.pi:+.6f}  Delta {2 * np.pi / x[s.n]:.8f}  omega {x[s.n]:.6f}", flush=True)
names = list(F)
for i, a in enumerate(names):
    for b in names[i + 1:]:
        d = [np.linalg.norm(F[a][n] - F[b][n]) / np.linalg.norm(F[b][n]) for n in (0, 1)]
        print(f"distance {a} - {b}: center profile {d[0]:.2e}, fields to v = 0.5 {d[1]:.2e}")
