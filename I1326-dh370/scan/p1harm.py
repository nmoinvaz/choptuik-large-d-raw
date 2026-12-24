"""p1harm.py STATE...: p1's harmonics of a form S state (odd field, samples on theta_j = pi j / M): its top harmonic (M-3, M-1) over
max |p1| (th_M's number for p1), amplitude over max |p1| at harmonics 16, 32, 48, 64, 80 (odd neighbour), and the slope s of
ln amp_h against h by least squares over the odd h in [20, 0.75 M] with its amplitude at h = 0; one JSON line per state.
--mutate plants amp_h = exp(-0.2 h) in p1 and the line must read slope -0.2 (exit 1 if it does not)."""
import os, sys, json
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326h/hp"))
import numpy as np
from octo_corrector import load_o
mut = "--mutate" in sys.argv
rc = 0
for path in [a for a in sys.argv[1:] if not a.startswith("--")]:
    z8, meta = load_o(path)
    M = int(meta["M"])
    f = sum(np.asarray(q, float) for q in z8)[:M]
    th = np.pi * np.arange(M) / M
    if mut:
        f = sum(np.exp(-0.2 * h) * np.cos(h * th) for h in range(1, M, 2))
    amp = np.array([abs(np.sum(f * np.exp(-1j * h * th)) / M) for h in range(M + 1)])
    top = float(max(amp[M - 3], amp[M - 1]) / np.abs(f).max())
    hs = np.arange(21, int(0.75 * M) + 1, 2)
    sl, ic = np.polyfit(hs, np.log(amp[hs]), 1)
    if mut and abs(sl + 0.2) > 1e-6:
        rc = 1
    at = {str(h): float(amp[h] / np.abs(f).max()) for h in (17, 33, 49, 65, 81) if h < M}
    print(json.dumps(dict(D=meta["D_str"], M=M, top=top, slope=float(sl), lnA=float(ic), pmax=float(np.abs(f).max()), at=at)))
sys.exit(rc)
