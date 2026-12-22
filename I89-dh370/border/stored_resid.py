import sys
sys.path.insert(0, ".")
import numpy as np
import join2_krawczyk as K
import join2_border as B
K.setprec(1000)
for D in ("50.27", "50.2759", "50.28"):
    z0, d = K.load_z("/home/nathan/Source/out-89c/in/z_%s.json" % D)
    Jn = K.make_join(dict(D=D, ks="100", K="160"), "", tail=False)
    Fs, Js, R, C = K.scaled_FJ(Jn, z0)
    ser = B.series_values(Jn, z0)
    L = B.Lk_float(Jn, z0, 27, ser)
    print(D, "stored: max|F_s| %s" % max(abs(x.mid()) for x in Fs).str(3, radius=False), "sigma_min(L_27) %.3e" % np.linalg.svd(L, compute_uv=False)[-1], flush=True)
