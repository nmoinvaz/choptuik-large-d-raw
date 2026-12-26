"""pilot_Z.py NODE J...: the near columns (J+1, 1), (J+1, 3), (J, 1) at one e: the block part with the inverse of the
block at that e, the tail of the column itself and the tail of the recursion in absolute values."""
import sys, time
from fractions import Fraction
import numpy as np
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361d200/solver/inner_conv")
import nk_box_second as nk
import nk_box_second_lemma1 as l1m

f = l1m.fields(sys.argv[1])
e, w, MC = f["e"], f["w"], f["MC"]
L, Jw, M = 151, 160, 51
mE, mZ = nk.harm(L + 1), nk.harm(L)
rho = float(nk.RHO)
Pm = f["P"] - 2 * nk.pad_h(f["E"], 2 * MC)
F = nk.Fields(c=(f["c"], MC + 1), E=(f["E"], MC + 1), Pm=(Pm, 2 * MC), Y=(f["Y"], MC), Z=(f["Z"], MC))
nk.say(f"e = {e:.8g} omega = {w:.8f} JC = {f['Y'].shape[0] - 1}")
Fa = nk.Fields(c=(abs(f["c"]), MC + 1), E=(abs(f["E"]), MC + 1),
               Pm=(abs(f["P"]) + 2 * nk.pad_h(abs(f["E"]), 2 * MC), 2 * MC), Y=(abs(f["Y"]), MC), Z=(abs(f["Z"]), MC))
for J in (int(x) for x in sys.argv[2:]):
    t0 = time.time()
    blk = nk.Block(J, M)
    fac = nk.factors(J, mZ, e, w, rho)
    phi, _ = nk.center_phi(F, J, mZ, fac["al"])
    F.a["Phi"] = (phi, int(mZ[-1])); F.cache = {}
    sel = np.searchsorted(mZ, blk.mu)
    nus = np.arange(1, M + 1, 2)
    P = np.zeros((blk.n - 1, 1 + len(nus) * (J + 1)), complex)

    def keep(p, o):
        if p <= J: P[p * blk.nm:(p + 1) * blk.nm, :o.shape[0]] = o[:, sel].T

    nk.deriv(F, fac, J, J, nus, mE, mZ, True, False, keep)
    nk.say(f"  J = {J}: block columns after {time.time() - t0:.0f} s")
    A = np.linalg.inv(blk.square(P, nus))
    v = np.abs(A).sum(axis=0)
    nk.say(f"  inverse after {time.time() - t0:.0f} s: a = {v.max():.3e}, n = {blk.n}")
    for nu in (1, 3, 9):
        cols = 1 + J + 2
        D = np.zeros((J + 40 + 1, cols, len(mZ)), complex)

        def keep2(p, o):
            D[p, :o.shape[0]] = o

        fac2 = nk.factors(J + 40, mZ, e, w, rho)
        phi2, _ = nk.center_phi(F, J + 40, mZ, fac2["al"]); F.a["Phi"] = (phi2, int(mZ[-1])); F.cache = {}
        nk.deriv(F, fac2, J + 40, J + 1, np.array([nu]), mE, mZ, False, False, keep2)
        inside = np.zeros((J + 41, len(mZ)), bool); inside[:J + 1, sel] = True
        for q in (J + 1, J):
            k = q                                  # without omega, column q is at index q
            u = -D[:J + 1, k][:, sel].ravel()
            u = np.concatenate([u, [0]])
            h = np.zeros(blk.n, complex)
            if q <= J:
                idx = q * blk.nm + int(np.where(blk.mu == nu)[0][0]); h[idx] = 1; u[idx] += 1
            block = float(np.abs(h - A @ u).sum()); tail = float(np.abs(D[:, k][~inside]).sum())
            faca = nk.factors(Jw, mZ, None, None, rho, absolute=True, b=e, wmin=w * (1 - 1e-6))
            tot = np.zeros(J + 2)
            phia, _ = nk.center_phi(Fa, Jw, mZ, faca["al"]); Fa.a["Phi"] = (phia, int(mZ[-1])); Fa.cache = {}

            def keep3(p, o):
                k = o.shape[0]
                tot[:k] += o.sum(axis=1) - (o[:, sel].sum(axis=1) if p <= J else 0.0)

            nk.deriv(Fa, faca, Jw, J + 1, np.array([nu]), mE, mZ, False, False, keep3)
            nk.say(f"  J = {J} column ({q}, {nu}): block {block:.4f} tail {tail:.4f} Z_col {block + tail:.4f} "
                   f"tail_abs {tot[q]:.4f} Z_abs {block + tot[q]:.4f}")
    nk.say(f"  J = {J} done after {time.time() - t0:.0f} s")
