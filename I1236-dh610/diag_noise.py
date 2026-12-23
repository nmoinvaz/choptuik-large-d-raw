import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import s9_check as sc
s, zh, zl, M = sc.stored(sys.argv[1], 4)
eta = float(sys.argv[2])
ch, cl = cd.lift(s, zh, zl)
F0 = np.asarray(s.residual_c(ch, cl, eta, 0.0)[0])
F1 = np.asarray(s.residual_c(ch, cl, eta, 0.0)[0])
print("same input twice: max diff", np.abs(F0 - F1).max(), flush=True)
rng = np.random.default_rng(1)
d = rng.standard_normal(len(ch))
d *= np.abs(ch).max() / np.abs(d).max()
for eps in (1e-30, 1e-25, 1e-20, 1e-16, 1e-12, 1e-8):
    Fp = np.asarray(s.residual_c(ch + eps * d, cl, eta, 0.0)[0])
    Fm = np.asarray(s.residual_c(ch - eps * d, cl, eta, 0.0)[0])
    print(f"eps {eps:g}: |F(z+e d)-F(z-e d)|/(2 eps) max {np.abs(Fp - Fm).max() / (2 * eps):.3e}; |F(z+)+F(z-)-2F(z)| {np.abs(Fp + Fm - 2 * F0).max():.2e}", flush=True)
