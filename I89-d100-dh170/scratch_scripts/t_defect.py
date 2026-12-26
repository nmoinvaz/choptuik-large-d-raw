import sys, time
sys.path.insert(0, "/home/nathan/Source/choptuik-89hb/solver/inner_conv")
import numpy as np
import far_weighted as fw
for name, Mc in [("c90_73_90_100", 73), ("c90_85_90_100", 85)]:
    t = time.time(); fl = fw.Fields(f"/home/nathan/Source/out-89hb/c/{name}.npz", 0.04, 160, 150); L = fl.L
    F = fl.Yn - fl.Y; N = F.shape[0]; mu = np.arange(-L, L + 1)
    for J0 in (90.0,):
        Wt = fw.weights(N, L, 2.0, J0); Fw = F * Wt
        out = (np.arange(N)[:, None] <= 90) & (np.abs(mu)[None, :] <= Mc)
        far = np.where(out, 0, Fw); print(name, "Mc", Mc, f"time {time.time()-t:.0f}s res_max {fl.res:.2e} |F|_H {np.sqrt((np.abs(Fw)**2).sum()):.3e} far-rows |F|_H {np.sqrt((np.abs(far)**2).sum()):.3e} l1 far {np.abs(np.where(out,0,F)).sum():.3e}")
        for lo in range(Mc - 8, 2 * Mc + 4, 8):
            sel = (np.abs(mu) >= lo) & (np.abs(mu) < lo + 8); print(f"   |mu| {lo}-{lo+7}: |F|_H {np.sqrt((np.abs(Fw[:, sel])**2).sum()):.2e} max {np.abs(F[:, sel]).max():.2e}")
        pw = (np.arange(N) >= 70); print("   powers >= 70, |mu|<=Mc: |F|_H", np.sqrt((np.abs(Fw[pw][:, np.abs(mu) <= Mc])**2).sum()))
