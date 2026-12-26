import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-89hb/solver/inner_conv")
import numpy as np, far_weighted as fw
fl = fw.Fields("/home/nathan/Source/out-89hb/c/c90_73_90_100.npz", 0.04, 130, 90)
print("dH l1 (Lemma C, sigma 0)", fw.bound_high(fl, 90, 0.0, 90.0, kind="l1", jh=None)["Op"])
for g in (0.0, 0.1, 0.2, 0.3, 0.4): print("sigma", g, "Op l1 jh0", fw.bound_high(fl, 90, 0.0, 90.0, sigma=g, kind="l1", jh=0)["Op"])
