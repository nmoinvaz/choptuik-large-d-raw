"""Pilot numbers for #1135 item 10 (hW): nu |rho^1_{j0}| at w = 2 pi / 1.64389375, and the hand bound for nu >= 4."""
import mpmath as mp
mp.mp.dps = 40
w = 2 * mp.pi / mp.mpf("1.64389375")


def rho1(nu, J):
    r = mp.mpf(1)
    for m in range(J):
        a1 = ((m + mp.mpf(1) / 2) ** 2 + w ** 2 / 4) * ((m + 1) ** 2 + w ** 2 / 4)
        an = ((m + mp.mpf(1) / 2) ** 2 + nu ** 2 * w ** 2 / 4) * ((m + 1) ** 2 + nu ** 2 * w ** 2 / 4)
        r *= mp.sqrt(a1 / an)
    return r


W = mp.mpf("4.729e-4")
for nu in (2, 3, 4, 5):
    print("nu", nu, "nu|rho_j0| =", mp.nstr(nu * rho1(nu, max(2 * nu, 10)), 8), " nu|rho_2| =", mp.nstr(nu * rho1(nu, 2), 6))
K = mp.mpf(1)
for m in range(10):
    K *= 4 * mp.sqrt(((m + mp.mpf(1) / 2) ** 2 + w ** 2 / 4) * ((m + 1) ** 2 + w ** 2 / 4)) / w ** 2
print("K =", mp.nstr(K, 8), " K/4^19 =", mp.nstr(K / 4 ** 19, 6), " W =", W)
print("max over nu = 3..401:", max((mp.mpf(nu) * rho1(nu, max(2 * nu, 10)), nu) for nu in range(3, 402)))
