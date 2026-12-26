"""pilot_far.py NODE J: Lemma 8's and Lemma 7's bounds at one e for several nu1, with the node's fields in absolute
values and a-dagger = 2.1e7."""
import math, sys
import numpy as np
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361d200/solver/inner_conv")
import nk_box_second as nk
import nk_box_second_lemma1 as l1m

f = l1m.fields(sys.argv[1]); J = int(sys.argv[2]); e, w, MC = f["e"], f["w"], f["MC"]
L, Jw, M, rho = 151, 160, 51, float(nk.RHO)
F = nk.Fields(c=(abs(f["c"]), MC + 1), E=(abs(f["E"]), MC + 1),
              Pm=(abs(f["P"]) + 2 * nk.pad_h(abs(f["E"]), 2 * MC), 2 * MC), Y=(abs(f["Y"]), MC), Z=(abs(f["Z"]), MC))
a = 2.1e7
for nu1 in (91, 71, 61):
    mE, mZ = nk.harm(L), nk.harm(L + 1)
    mueff = np.maximum(1, nu1 + 1 - np.abs(mZ))
    fac = nk.factors(Jw, mZ, None, None, rho, absolute=True, b=e, wmin=w * (1 - 1e-6), mueff=mueff)
    nc = J + 2
    tot = np.zeros(nc); blk = np.zeros(nc); inside = np.abs(mZ) >= nu1 + 1 - M

    def keep(p, o):
        k = o.shape[0]
        tot[:k] += o.sum(axis=1)
        if p <= J: blk[:k] += o[:, inside].sum(axis=1)

    F.cache = {}; F.lcache = {}
    nk.deriv(F, fac, Jw, J + 1, np.array([0]), mE, mZ, False, False, keep)
    z = tot + a * blk
    nk.say(f"J = {J} nu1 = {nu1}: largest tail {tot.max():.4f}, largest a x block {a * blk.max():.3e}, "
           f"Z_far_mu about {z.max():.4f} at power {int(z.argmax())}")
# Lemma 7, with the norms up to every power
n = {k: float(np.abs(f[k]).sum()) for k in ("Y", "c", "E", "Z", "P")}
rh, e1, beta = rho / (2 * (J + 3)), e / (1 - e), 1 / rho
k = 1 + e1 * rho * n["E"]
g = k * e * rho * n["Z"] * beta * n["c"] * rh * n["Y"] + e1 * rho * (n["P"] + 2 * n["E"])
dE = k * (n["Y"] + e * rho * n["Z"] * beta * n["c"]) / (1 - g)
dc = n["c"] * rh * dE; dZ = beta * (dc * n["Y"] + n["c"])
nk.say(f"J = {J}: Z_far_j about {(1 / (2 * J + 3) + e) * (dc * n['Z'] + n['c'] * dZ):.4f}")
