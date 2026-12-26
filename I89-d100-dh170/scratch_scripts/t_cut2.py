import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-89hb/solver/inner_conv")
import numpy as np, far_weighted as fw
for L in (90, 123):
    fl = fw.Fields("/home/nathan/Source/out-89hb/c/c90_73_90_100.npz", 0.04, 130, L)
    print("L", L, "res", fl.res)
    for g in (0.2, 0.24, 0.26, 0.28, 0.30, 0.32, 0.34):
        print(" ", g, fw.bound_high(fl, 90, 2.0, 90.0, sigma=g, kind="H", jh=0)["Op"])
