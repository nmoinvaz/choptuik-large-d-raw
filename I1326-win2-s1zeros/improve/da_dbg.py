import da, mpmath as mp, lapl, planted
import third_zero as tz
fam = tz.Planted("kummer", 1.187)
mp.mp.dps = 50
truth = complex(fam.x1("1.19"))
sig = tz.to_str(planted.noisy(fam.sigma("1.19", 23), 99, 1e-12))
mp.mp.dps = lapl.DPS
c = lapl.laplace_coeffs(tz.as_mpc(sig))
zeta = lapl.domb_sykes(c, len(c) - 3)[0]
print("zeta", complex(zeta), "truth", truth)
for order in (1, 2):
    for degs, K in da.members(23, order)[::5]:
        ct, info = da.da_extend(c, degs, K, tz.NSER)
        ok, why = lapl.admissible(c, ct, zeta, abs(truth), info, 23)
        x1, zi = lapl.find_zero(ct, mp.mpc(truth))
        print(order, degs, K, "growth %.3f" % float(lapl.growth(ct, tz.NSER)), why, "x1-truth", "%.2e" % abs(complex(x1) - truth), zi["converged"])
