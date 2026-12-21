"""b5_system.check_limit at M = 3 for two eps: |f_eps - f_0| |z|^2/eps must not depend on eps if the limit is O(eps)"""
import random, sys
import mpmath as mp
sys.path.insert(0, ".")
import b5_system as BS
BS.set_M(int(sys.argv[1]))
ODD, EVEN = BS.ODD, BS.EVEN
mp.mp.dps = 100
for e in ("1e-30", "1e-40"):
    rnd = random.Random(99)
    worst = mp.mpf(0)
    for _ in range(5):
        cr = lambda: mp.mpc(rnd.uniform(-1, 1), rnd.uniform(-1, 1))
        z = mp.mpc(rnd.uniform(0.005, 0.05), rnd.uniform(-0.02, 0.02))
        w = mp.mpf(rnd.uniform(1, 4))
        P = {mu: 2 * cr() for mu in ODD}
        Phi = {mu: cr() * z for mu in ODD}
        C = {k: (1 if k == 0 else 0) + 0.1 * cr() for k in EVEN}
        vt = {k: cr() for k in EVEN}
        eps = mp.mpf(e)
        a = BS.Model(w, eps, mp).f_eps(z, P, Phi, C, vt)
        b = BS.Model(w, 0, mp).f_0(z, P, Phi, C, vt)
        for i in range(3):
            for k in a[i]:
                worst = max(worst, abs(a[i][k] - b[i][k]) * abs(z) ** 2 / eps)
    print(f"M = {BS.M}, eps = {e}: worst |f_eps - f_0| |z|^2/eps = {mp.nstr(worst, 6)}")
