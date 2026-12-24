"""dz.py GUESS.npz ITERATE.npz [--mutate]: where the difference of two form S states (same D, M, nodes) is largest, by group
(p1, c0, node p/m/c, m_h): max |dz|, the harmonic of its largest component, and the share of its spectrum above harmonic 24.
--mutate adds 1e-3 at harmonic 41 to p1 of the iterate: the report must then name p1 and harmonic 41."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326h/hp"))
import numpy as np
from octo_corrector import load_o
import form_s as fs
mut = "--mutate" in sys.argv
a, b = [x for x in sys.argv[1:] if not x.startswith("--")]
za, ma = load_o(a); zb, mb = load_o(b)
M, K = int(ma["M"]), len(ma["nodes"])
d = sum(np.asarray(q, float) for q in zb) - sum(np.asarray(q, float) for q in za)
th = np.pi * np.arange(M) / M
if mut:
    d[:M] += 1e-3 * np.cos(41 * th)
rows = []
for nm, sl in fs.groups_s(M, K).items():
    f = d[sl]
    amp = np.array([abs(np.sum(f * np.exp(-1j * h * th)) / M) for h in range(M + 1)])
    h = int(np.argmax(amp))
    hi = float(amp[25:].max()) if M > 25 else 0.0
    rows.append((nm, float(np.abs(f).max()), h, float(amp[h]), hi))
rows.sort(key=lambda r: -r[1])
print(f"max |dz| over all groups {rows[0][1]:.3e}; Delta {d[-1]:+.3e}")
print("group  max|dz|  peak harmonic  amp  max amp above 24")
for r in rows[:12]:
    print(f"{r[0]:5s} {r[1]:.3e} {r[2]:3d} {r[3]:.3e} {r[4]:.3e}")
