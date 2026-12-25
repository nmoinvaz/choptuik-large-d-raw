"""show.py STATE.npz...: p1's harmonics, and the top of each group's harmonics relative to its largest value."""
import sys
import numpy as np
import form_s as fs
from harm import harm, is_odd
from octo_corrector import load_o

for path in sys.argv[1:]:
    z, meta = load_o(path)
    M, K = int(meta["M"]), len(meta["nodes"])
    v = np.asarray(z[0]) + np.asarray(z[1])
    g = fs.groups_s(M, K)
    print(f"{path}: M {M} nodes {meta['nodes']} kf {meta.get('kfreeze')} held {meta.get('held')} Delta {v[-1]:.11f}")
    print("  p1 " + " ".join(f"{h}:{x:.1e}" for h, x in harm(v[g['p1']], True).items() if h < 32))
    for name in ("p1", "c0", "n0p", "mh"):
        h = harm(v[g[name]], is_odd(name))
        print(f"  {name} top " + " ".join(f"{k}:{h[k]:.1e}" for k in list(h)[-4:]) + f"  max |value| {np.abs(v[g[name]]).max():.2f}")
