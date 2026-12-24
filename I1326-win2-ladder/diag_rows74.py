import glob, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np, mpmath as mp
from octo_corrector import load_o
mp.mp.dps = 40
o = "D:/choptuik-ladder8-out/"
files = sorted(glob.glob(o + "ctl/[13]*74*.npz") + glob.glob(o + "states/ctl/1_D74.npz") + glob.glob(o + "states/s3r/D74*.npz")
               + glob.glob(o + "states/s4k9/D74*.npz") + glob.glob(o + "states/s5k9/D74*.npz") + glob.glob(o + "states/s6/D74*.npz")
               + glob.glob(o + "states/s7_own/D74*.npz") + glob.glob(o + "grid/m48_5_74.npz") + glob.glob(o + "states/s6k/D74*.npz"))
for f in files:
    z, m = load_o(f)
    M = int(m["M"])
    th = np.pi * np.arange(M) / M
    p1 = sum(np.asarray(q)[:M] for q in z[::-1])
    h = [abs(2 / M * complex(p1 @ np.cos(n * th), p1 @ np.sin(n * th))) for n in (1, 3, 5)]
    d = mp.fsum(mp.mpf(float(q[-1])) for q in z[:4])
    print(f.replace(o, ""), M, m.get("kfreeze"), m.get("ks"), mp.nstr(d, 14), f"A {h[0] * float(mp.sqrt(mp.mpf(m['D_str']) - 2)):.6f} h3/h1 {h[1] / h[0]:.5f} h5/h1 {h[2] / h[0]:.5f} F {m.get('F')}")
