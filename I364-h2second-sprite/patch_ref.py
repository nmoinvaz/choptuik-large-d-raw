s=open('/home/sprite/w364w/solver/proof/j1_h2_second.py').read()
a=s.index("    xP = np.zeros((N, NO)); y = np.zeros((N, NO)); xC = np.zeros((N, NE))\n    for i in range(N):\n        K = np.exp")
b=s.index("    return dict(xP=xP[-1], xF=y[-1] / ab[-1], xC=xC[-1])")
new='''    xP = np.zeros((N, NO)); y = np.zeros((N, NO)); xC = np.zeros((N, NE))
    GFF = np.array([consts[c_]["FF"] + lj / cells[c_]["rmin"] for c_ in ci])
    GFP = np.array([consts[c_]["FP"] + lj for c_ in ci])
    GFC = np.array([consts[c_]["FC"] + lj for c_ in ci])
    RPh = np.array([consts[c_]["RPhi"] for c_ in ci])
    XV = np.array([xv0 + 2 * consts[c_]["TF"] / cells[c_]["sinphi"] for c_ in ci])
    CPm = np.array([consts[c_]["CP"] for c_ in ci])
    CCm = np.array([consts[c_]["CC"] for c_ in ci])
    Cvm = np.array([consts[c_]["Cv"] for c_ in ci])
    RCv = np.array([consts[c_]["RC"] for c_ in ci])
    for i in range(N):
        K = np.exp((h[: i + 1] - h[i]) / 2)
        Kz = np.exp((h[0] - h[i]) / 2)
        wt = w[: i + 1].copy()
        wt[-1] *= 0.5
        for it in range(3):
            xPi, yi, xCi = xP[: i + 1].copy(), y[: i + 1].copy(), xC[: i + 1].copy()
            if it == 0 and i > 0:
                xPi[i], yi[i], xCi[i] = xP[i - 1], y[i - 1], xC[i - 1]
            elif it > 0:
                xPi[i], yi[i], xCi[i] = xP[i], y[i], xC[i]
            integ = (np.einsum("jmk,jk->jm", GFF[: i + 1], yi) + np.einsum("jmk,jk->jm", GFP[: i + 1], xPi)
                     + np.einsum("jmk,jk->jm", GFC[: i + 1], xCi) + RPh[: i + 1] + lj * XV[: i + 1].max(axis=1)[:, None]) / ab[: i + 1, None]
            y[i] = y0 * Kz + (wt * K).dot(integ)
            xP[i] = xP0 + 0.5 * (wt[:, None] * (yi / ab[: i + 1, None])).sum(axis=0)
            xC[i] = xC0 + (wt[:, None] * (np.einsum("jnk,jk->jn", CPm[: i + 1], xPi) + np.einsum("jnk,jk->jn", CCm[: i + 1], xCi)
                                          + np.einsum("jnk,jk->jn", Cvm[: i + 1], XV[: i + 1]) + RCv[: i + 1])).sum(axis=0)
'''
s=s[:a]+new+s[b:]
open('/home/sprite/w364w/solver/proof/j1_h2_second.py','w').write(s)
