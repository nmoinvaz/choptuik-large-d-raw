"""A1 evidence: shoot_mp's orbit from P_s at r = r* + d: class and max S. Re-implements shoot_mp.run with tracking."""
import sys, json, time
sys.argv = ['x']
sys.path.insert(0, 'REVIEW_CHECKOUT/solver/harmony/implosion')
import mpmath as mp
import shoot_mp as sh

def run_track(r, side=1, smax=mp.mpf(10)**40, maxsteps=200000):
    a, la, lb = sh.manifold(r)
    tol = mp.mpf(10)**(-mp.mp.dps + 4)
    nrm = [abs(c[0]) + abs(c[1]) for c in a]
    rad = min((nrm[j]/nrm[sh.NT])**(mp.mpf(1)/(sh.NT - j)) for j in (sh.NT//2, 3*sh.NT//4))
    u0 = rad*(tol/nrm[sh.NT])**(mp.mpf(1)/sh.NT)/rad if nrm[sh.NT] > 0 else mp.mpf("0.1")
    u0 = min(u0, rad/3)
    u = side*u0
    W = mp.fsum(c[0]*u**j for j, c in enumerate(a)); Z = mp.fsum(c[1]*u**j for j, c in enumerate(a))
    sgn = 1 if la > 0 else -1
    dw0 = mp.sign(1 + sh.cWw*W + sh.cWz*Z); dz0 = mp.sign(1 + sh.cZw*W + sh.cZz*Z)
    Smax = mp.mpf(0); Tat = None
    p = sh.p
    for step in range(maxsteps):
        Ws, Zs = sh.series_coeffs(r, W, Z, sgn, p)
        m1 = max(abs(Ws[p]) + abs(Zs[p]), mp.mpf(10)**(-mp.mp.dps*2))
        m2 = max(abs(Ws[p-1]) + abs(Zs[p-1]), mp.mpf(10)**(-mp.mp.dps*2))
        scale = 1 + abs(W) + abs(Z)
        h = min((tol*scale/m1)**(mp.mpf(1)/p), (tol*scale/m2)**(mp.mpf(1)/(p-1)))
        while True:
            Wn = mp.polyval(Ws[::-1], h); Zn = mp.polyval(Zs[::-1], h)
            dw = 1 + sh.cWw*Wn + sh.cWz*Zn; dz = 1 + sh.cZw*Wn + sh.cZz*Zn
            cw, cz = mp.sign(dw) != dw0, mp.sign(dz) != dz0
            if cw and cz:
                h /= 2; continue
            break
        S = (Wn - Zn)/2
        if S > Smax: Smax = S; Tat = (Wn + Zn)/2
        if cw: return "D_W", step, Smax, Tat, (Wn, Zn)
        if cz: return "D_Z", step, Smax, Tat, (Wn, Zn)
        W, Z = Wn, Zn
        if abs(W) + abs(Z) > smax: return "big", step, Smax, Tat, (W, Z)
    return "none", maxsteps, Smax, Tat, (W, Z)

if __name__ == "__main__":
    dps = int(sys.argv[1]) if len(sys.argv) > 1 else 50
