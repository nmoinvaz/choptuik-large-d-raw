"""liftab.py D...: Delta at M 64, 80 and 96 of the lifted states (sum of the eight parts' last entry, 45 digits), the differences, and each state's stored |F|"""
import os, sys, glob
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326h/hp"))
import mpmath as mp
from octo_corrector import load_o
R = os.path.expanduser("~/Source/rawpush.1326d/I1326-dh370/scan/full/lift/")
mp.mp.dps = 45
def delta(path):
    z8, meta = load_o(path)
    return mp.fsum(mp.mpf(float(p[-1])) for p in z8), meta.get("F")
for D in sys.argv[1:]:
    f64 = R + f"M64_knone_D{D}_d5/jump_s_D{float(D):.4f}.npz"
    if not os.path.exists(f64):
        f64 = glob.glob(R + f"*M64_knone_D{D}*/jump_s_D{float(D):.4f}*.npz")[0]
    out = {}
    for M, d in ((64, f64), (80, R + f"rs80_M80_knone_D{D}_s/jump_s_D{float(D):.4f}.npz"), (96, R + f"rs96_M96_knone_D{D}_s/jump_s_D{float(D):.4f}.npz")):
        if os.path.exists(d):
            out[M] = delta(d)
    s = f"D {D}: Delta64 {mp.nstr(out[64][0], 20)}"
    if 80 in out: s += f"; 80-64 {mp.nstr(out[80][0] - out[64][0], 4)}"
    if 96 in out: s += f"; 96-80 {mp.nstr(out[96][0] - out[80][0], 4)}; 96-64 {mp.nstr(out[96][0] - out[64][0], 4)}; |F| {out[64][1]:.1e} {out[80][1]:.1e} {out[96][1]:.1e}"
    print(s)
