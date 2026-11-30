"""#1129 scratch: the factored Jacobian at a converged factored state under several settings (kfreeze, freeze_m,
two_pi): max |F|, LU pivots, the Delta gain sum |J^-T e_Delta| and gain x max |F|; for each, the right near-null
direction (the Newton step) and the left one (J^-T e_Delta) by block, with the cosines between blocks (signs)"""
import sys
import numpy as np
import mpmath as mp
sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
import form_s
from factored_check import kernel_report
from octo_corrector import load_o, o8
print("kernel", kernel_report(), flush=True)
z8, mt = load_o(sys.argv[1])
out = sys.argv[2]
M = int(mt["M"])
with mp.workdps(60):
    D = mp.mpf(mt["D_str"])
z = [np.ascontiguousarray(p) for p in o8(z8)]
L = len(z[0])
def cos(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
res = {}
SET = ((mt["kfreeze"], 0, 1), (None, 0, 1), (mt["kfreeze"], 1, 1), (mt["kfreeze"], 0, 0))
for kf, fm, tp in (SET[:1] if sys.argv[3:] == ["base"] else SET):
    s = form_s.make_solver_s(D, M, mt["nodes"], kt=int(mt.get("kt", 36)), kc=int(mt["kc"]), ks=int(mt["ks"]),
                             threads=2, kfreeze=kf, segs=None, mob=float(mt["hmob"]))
    s.set_two_pi(tp)
    s.set_freeze_m(fm)
    F = s.residual_s(z)
    nF = float(np.abs(np.asarray(F[0]) + np.asarray(F[1])).max())
    d, _, pmin, pmax = s.newton_s(list(z), 0)
    d0 = np.asarray(d[0])
    eD = np.zeros(L); eD[-1] = 1.0
    g = np.asarray(s.olu_solve([eD] + [np.zeros(L)] * 7, True)[0])
    gain = float(np.abs(g).sum())
    tag = f"kf{kf}_fm{fm}_tp{tp}"
    res[tag + "_d"], res[tag + "_g"] = d0, g
    dn, gn = d0 / np.abs(d0).max(), g / np.abs(g).max()
    o = 2 * M
    print(f"{tag}: max |F| {nF:.3e}; pivots {pmin:.3e} .. {pmax:.3e}; gain {gain:.3e}, gain x |F| {gain * nF:.3e}; "
          f"step: |d| {np.abs(d0).max():.3e}, d_Delta {d0[-1]:.3e}", flush=True)
    print(f"  right: cos(node p, node m) {cos(dn[o:o + M], dn[o + M:o + 2 * M]):+.6f}, cos(p1, m_h) "
          f"{cos(dn[:M], dn[5 * M:6 * M]):+.6f}, cos(p1, node p) {cos(dn[:M], dn[o:o + M]):+.6f}; |c0| "
          f"{np.abs(dn[M:2 * M]).max():.2e}, |node c| {np.abs(dn[4 * M:5 * M]).max():.2e}", flush=True)
    print(f"  left: cos(centre p, centre m) {cos(gn[:M], gn[M:2 * M]):+.6f}, cos(centre p, horizon p) "
          f"{cos(gn[:M], gn[3 * M:4 * M]):+.6f}, cos(centre m, horizon m) {cos(gn[M:2 * M], gn[4 * M:5 * M]):+.6f}; "
          f"|centre c| {np.abs(gn[2 * M:3 * M]).max():.2e}, |horizon c| {np.abs(gn[5 * M:6 * M]).max():.2e}, "
          f"phase {gn[-1]:.2e}", flush=True)
np.savez(out, **res)
