"""Forecast of ln n0(3) for proof/B3_scope.md (#364), by the competition of notes/P7_scope.md 4.1, in the architecture
of Theorem B(1). Conjecture: it scales M = 1's certified pieces by desk ratios and keeps the unknown M = 3 constants at
their M = 1 values. Not a certificate and not a computation of any M = 3 constant.

    ln n0 = 1/(2 u*) + (1 - mu_+) ln u* + ln(||V^-1|| (x_Phi,-1 + x_Phi,+1)) + (B7's margin),   u* = Z cos(kappa)
"""
import math

KAPPA = 0.3
# M = 1, certified (proof/B_chain.md 3.2, 8.3, 15; proof/B5_inner.md 5.4)
LN_N0_1, LN_CE_1 = 89.75, 76.942                  # B7 threshold; C_E at d0 = 1e7 (b5_jump_d0_1e7.json)
Z1, ZMAX1 = 0.0085, 0.009                         # working Z and the closing radius Z_max ~ 0.009
U1 = 0.0081                                       # the fixed matching point u* (B_chain.md 1, 3.1)
MU1, VINV1, XPHI1 = 1.7313, 1.481, 39861 + 38849  # mu_+ (B_chain 2.1), ||V^-1||, x_Phi (B_chain 3.2)
RP1 = 0.14 ** 2                                   # lemma S over K at M = 1 (B5_inner 5.4: 0.952 at R+ = 0.14^2)
MARGIN = LN_N0_1 - LN_CE_1                        # B7's margin at M = 1
REST = math.log(VINV1 * XPHI1)                    # kept at the M = 1 value
# M = 3 inputs
MU3 = 2.23701                                     # max Re of G's eigenvalues at A(3)'s centre (coeffs_t0.log)
RATIOS = {"Perron root of |d(tG0)/dP|": 4.306, "max |3 + 2 s_mu|": 3.529, "largest entry of |d(tG0)/dP|": 5.774}
SCAN = [(0.09, 0.6437), (0.1, 0.8252)]            # lemma S(3) contraction at k = 20 (lemmaS_scan_M3.json)


def ln_n0(u, mu):
    return 1 / (2 * u) + (1 - mu) * math.log(u) + REST + MARGIN


print(f"M = 1 check: u* = {U1:.5f}, 1/(2u*) = {1 / (2 * U1):.3f}, (1 - mu+) ln u* = {(1 - MU1) * math.log(U1):.3f} "
      f"(u*^(1-mu+) = {U1 ** (1 - MU1):.2f}), ln(||V^-1|| x_Phi) = {REST:.3f}, B7 margin = {MARGIN:.2f}; "
      f"sum = {ln_n0(U1, MU1):.2f} (certified 89.75)")
# (a) lemma S(3)'s coverage, R+ sin(pi/4 - kappa), with Z <= coverage
(r0, c0), (r1, c1) = SCAN
r_lim = r1 + (r1 - r0) * math.log(1 / c1) / math.log(c1 / c0)       # log-linear extrapolation to contraction 1
for tag, rp in (("certified R+ = 0.1^2", 0.1 ** 2), (f"extrapolated R+ = {r_lim:.4f}^2", r_lim ** 2)):
    z = rp * math.sin(math.pi / 4 - KAPPA)
    u = z * math.cos(KAPPA)
    print(f"(a) lemma S(3) coverage, {tag}: Z <= {z:.5f}, u* <= {u:.5f}, 1/(2u*) >= {1 / (2 * u):.1f}, "
          f"ln n0(3) >= {ln_n0(u, MU3):.1f}")
# (b) the fast-row loop of B5(1): Z_max scales as 1/(loop coefficient), with Z/Z_max as at M = 1
for tag, q in RATIOS.items():
    z = Z1 / q
    u = z * math.cos(KAPPA)
    print(f"(b) fast-row loop scaled by {tag} = {q}: Z ~ {z:.5f}, u* ~ {u:.5f}, 1/(2u*) ~ {1 / (2 * u):.0f}, "
          f"ln n0(3) ~ {ln_n0(u, MU3):.0f}")
print(f"each factor 10 in x_Phi or in 1/(B7's degree margin) adds {math.log(10):.2f} to ln n0")
