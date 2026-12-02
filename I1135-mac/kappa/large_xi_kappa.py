"""Part 4 of check_kappa.py (run by it with exec; uses part 3's Gy, Yin, kappa): numerical evidence on eq:kappa past
|z| = 1. Not a pass criterion.

At n = 1001.5, s = 1, μ = 1, ω = 3.82, θ = 0.4, arg ξ = 0.7, a = <F²> and P = Π(θ) of the test F, r = Gy(√n ξ) /
(Y_in κ) − 1 from the closed form `Gy` of DSS/LemmaB51Kappa.lean (part 2 checks that form against the quadrature
continuation for |ξ| ≤ 1). Expanding (1 − t)^{n/2} e^{...} with t = 1/(nz) gives 1 + r = (1 − t)^c e^{−1/(4nz²) − ...},
c = <F²> − 1 − iμω, so r = −c/(nz) − 1/(4nz²) + O(1/(nz)²): |r|·n|z| tends to |c| as |z| grows, and |r|·n|z|²
grows like |c||z|.
"""
mp.mp.dps = 40
nL, sL, muL, omL, thL, argL = mp.mpf("1001.5"), 1, 1, mp.mpf("3.82"), mp.mpf("0.4"), mp.mpf("0.7")
cL = A2 - 1 - I_ * muL * omL
PL = Pi(thL, omL)
print("  |c| = %s" % mp.nstr(abs(cL), 6))
print("  %6s %12s %12s %12s %14s" % ("|ξ|", "|r|", "|r| n|z|", "|r| n|z|²", "|r − lead|/|r|"))
for rho in ("0.25", "0.5", "1", "2", "4", "8", "16"):
    xiL = mp.mpf(rho) * mp.expj(argL)
    zL = xiL ** 2
    rL = Gy(nL, A2, muL, omL, thL, PL, mp.sqrt(nL) * xiL) / (Yin(A2, muL, omL, thL, PL, xiL)
                                                              * kappa(sL, nL, A2, muL, omL)) - 1
    lead = -cL / (nL * zL) - 1 / (4 * nL * zL ** 2)
    print("  %6s %12s %12s %12s %14s" % (rho, mp.nstr(abs(rL), 4), mp.nstr(abs(rL) * nL * abs(zL), 4),
                                         mp.nstr(abs(rL) * nL * abs(zL) ** 2, 4), mp.nstr(abs(rL - lead) / abs(rL), 3)))
mp.mp.dps = 60
