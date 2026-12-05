"""float64 effect of the four raw sites of entire_cert.py left after the resummed fit is routed (I1191 item 5).
Run from solver/proof: venv python measure_entire.py <scan dir> <K>."""
import os, sys, json
import numpy as np
import mpmath as mp
sys.path.insert(0, os.getcwd())
import entire_cert as E
E.SCAN = os.path.abspath(sys.argv[1])
K = int(sys.argv[2])
S = {w: E.load(w) for w in E.WFS}
mp.mp.dps = 60
out = {}


def rel(a, b):
    return float(abs(mp.mpc(a) - mp.mpc(b)) / abs(mp.mpc(b)))


# ratio_law and ratio_fit: the 2-parameter complex fit of sigma_k/sigma_{k+1} over k = 6..K-1 against the same fit in 60 digits
for wf in E.WFS:
    sig = S[wf]
    KK = len(sig) - 1
    rat = [sig[k] / sig[k + 1] for k in range(KK)]
    ks = list(range(6, KK))
    A = mp.matrix([[k, 1] for k in ks])
    c_mp, _ = mp.qr_solve(A, mp.matrix(rat[6:KK]))
    kap_np, beta_np = E.ratio_fit(sig, KK)
    kap_mp = 1 / c_mp[0]
    beta_mp = c_mp[1] * kap_mp
    out[f"ratio_fit wf {wf}"] = dict(kappa=rel(kap_np, kap_mp), beta=rel(beta_np, beta_mp))
# zeros_and_margins svd of the 2x2 Jacobian at K
kb = E.best_kbar(S[1.0], K)[0]
g = E.gcoef(S[1.0], kb, K)
z0 = mp.findroot(E.poly(g), mp.mpc(E.X0, 0))
A0 = mp.re(mp.sqrt(z0))
G = lambda a, w: E.poly(E.gcoef(S[w], kb, K))(a * a)
dA = mp.mpf("1e-6")
GA = (G(A0 + dA, 1.0) - G(A0 - dA, 1.0)) / (2 * dA)
Gw = (G(A0, 1.01) - G(A0, 0.99)) / mp.mpf("0.02")
J = np.array([[float(mp.re(GA)), float(mp.re(Gw))], [float(mp.im(GA)), float(mp.im(Gw))]])
sv = np.linalg.svd(J, compute_uv=False)
Jm = mp.matrix(J.tolist())
svm = mp.svd_r(Jm, compute_uv=False)
out["svd"] = dict(s1=float(abs(sv[0] - svm[0]) / svm[0]), s2=float(abs(sv[1] - svm[1]) / svm[1]))
# minimize: the resummed zero against a shift of kbar by the Nelder-Mead tolerance (xatol 1e-7) and by 100 times it
def zero_at(kbar):
    zs = {wf: mp.findroot(E.poly(E.gcoef(S[wf], kbar, K)), mp.mpc(E.X0, 0)) for wf in E.WFS}
    im = [float(mp.im(mp.sqrt(zs[w]))) for w in E.WFS]
    re = [float(mp.re(mp.sqrt(zs[w]))) for w in E.WFS]
    c = E.la.polyfit(E.WFS, im, 2)
    r = [x.real for x in np.roots(c) if abs(x.imag) < 1e-12 and 0.97 < x.real < 1.03]
    return re[1], im[1], r
base = zero_at(kb)
out["kbar"] = [str(mp.nstr(kb, 12))]
out["zero_base"] = base
for d in (1e-7, 1e-5):
    for dk in (mp.mpc(d, 0), mp.mpc(0, d)):
        z = zero_at(kb + dk)
        out[f"kbar + {dk}"] = dict(dRe=z[0] - base[0], dIm=z[1] - base[1], dw=[a - b for a, b in zip(z[2], base[2])])
print(json.dumps(out, indent=1, default=str))
