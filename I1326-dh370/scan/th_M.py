"""th_M.py STATE...: the relative size of the highest harmonics of each form S field at the state's own M (odd fields
M-3, M-1; even fields M-2, M), the way form_s.top_harmonics does at M 32 (29, 31 and 30, 32), whose harmonics are
fixed at 29-32 and so do not move with M."""
import os, sys, json
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326h/hp"))
import numpy as np, mpmath as mp
from octo_corrector import load_o
import form_s as fs
for path in sys.argv[1:]:
    z8, meta = load_o(path)
    M, K = int(meta["M"]), len(meta["nodes"])
    out = {}
    with mp.workdps(50):
        th = [mp.pi * j / M for j in range(M)]
        for nm, sl in fs.groups_s(M, K).items():
            f = [sum(mp.mpf(float(np.asarray(q)[i])) for q in z8) for i in range(sl.start, sl.stop)]
            odd = nm in ("p1", "mh") or nm[-1] in "pm"
            hs = (M - 3, M - 1) if odd else (M - 2, M)
            top = max(abs(sum(f[j] * mp.expj(-h * th[j]) for j in range(M)) / M) for h in hs)
            out[nm] = float(top / max(abs(v) for v in f))
    w = max(out, key=out.get)
    print(f"{path.split('scan/full/')[-1]}: M {M} D {meta['D_str']} kfreeze {meta.get('kfreeze')} top harmonic of the grid {out[w]:.2e} ({w})", flush=True)
