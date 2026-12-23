"""th_M4.py STATE...: the largest of the top four odd harmonics (M-7, M-5, M-3, M-1) of each odd form S field relative to its max"""
import os, sys, json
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
            if not (nm in ("p1", "mh") or nm[-1] in "pm"): continue
            f = [sum(mp.mpf(float(np.asarray(q)[i])) for q in z8) for i in range(sl.start, sl.stop)]
            odd = nm in ("p1", "mh") or nm[-1] in "pm"
            hs = (M - 7, M - 5, M - 3, M - 1) if odd else (M - 2, M)
            top = max(abs(sum(f[j] * mp.expj(-h * th[j]) for j in range(M)) / M) for h in hs)
            out[nm] = float(top / max(abs(v) for v in f))
    w = max(out, key=out.get)
    print(f"{path.split('scan/full/')[-1]}: M {M} D {meta['D_str']} kfreeze {meta.get('kfreeze')} top harmonic of the grid {out[w]:.2e} ({w})", flush=True)
