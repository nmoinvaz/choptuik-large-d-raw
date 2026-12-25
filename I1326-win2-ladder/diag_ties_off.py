"""How far each own-tied march state's tail ratios are from ladder_reduce.py's rule."""
import glob, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp
import numpy as np
from ladder_reduce import C
from ladder_8up_retie import both
from octo_corrector import load_o
mp.mp.dps = 70
out = []
for p in glob.glob("states/own_march/D*.npz"):
    z, m = load_o(p)
    has, rule = both([C(np.asarray(x)) for x in z[:4]], int(m["M"]), 5)
    out.append((float(m["D_str"]), max(float(abs(rule[n] - has[n])) for n in has)))
out.sort()
for lo, hi in ((63, 70.6), (70.6, 72)):
    part = [v for d, v in out if lo <= d < hi]
    print(f"D {lo} to {hi}: {len(part)} states, largest distance of the ratios from the rule's {max(part):.1e}")
