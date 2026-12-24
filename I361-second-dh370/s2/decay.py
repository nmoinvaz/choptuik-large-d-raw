import sys, numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-361nk/solver/inner_conv")
import conv
for f in ("../ref_nk/first21.npz", "second61.npz"):
    q, x = conv.load(f); D, w = q.unpack(x); L = q.L
    for den in (32, 40, 48):
        rho = 1 / den; col = (np.abs(D[:, L:]) * ((rho / q.rho) ** np.arange(D.shape[0]))[:, None]).sum(0)
        print(f, "rho 1/%d" % den, " ".join(f"mu{m}:{col[m]:.1e}" for m in (1, 11, 21, 31, 41, 51, 61) if m < len(col)))
