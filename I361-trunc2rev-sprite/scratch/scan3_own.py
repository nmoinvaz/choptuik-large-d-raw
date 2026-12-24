import math, itertools, sys
sys.path.insert(0, '/home/sprite/out361trunc2rev/scratch')
import zm_own as Z
RHO = Z.RHO; nf = Z.nf; n0 = Z.n0
sigs = [float(k) for k in nf if float(k) > 0 and RHO*nf[k]['e1']/2 < 200]
TAUS = [0.05*1.12**i for i in range(40)]
def theta(y, e, half=False):
    C = math.exp(RHO*e/2); ac = RHO*C*e*(0.5 if half else 1); aW = ac*y + C*y
    return (ac*C*y + C*aW)/RHO + C*C*y/RHO, C, ac, aW
def dtheta0(s, half=False):
    # first-order coefficient of the majorant in the shift: d/ds Theta'(y+s, e1 + y1 s + s^2/2) at 0, numerically (exact derivative of the smooth expression)
    h = 1e-6; f = lambda t: theta(nf[s]['y']+t, nf[s]['e1']+nf[s]['y1']*t+t*t/2, half)[0]
    return (f(h)-f(-h))/(2*h)
def rows(M, m, sg, tau, mode):
    f = math.exp(-sg*(M+1-m)) + Z.XA*math.exp(-sg*(2*M+2-Z.Mb-m))
    half = 'half' in mode
    if 'lin' in mode: return f*dtheta0(str(sg), half)*Z.UP
    return f*theta(nf[str(sg)]['y']+tau, nf[str(sg)]['e1']+nf[str(sg)]['y1']*tau+tau*tau/2, half)[0]/tau*Z.UP
def direct(M, m1, sd, sh, mode):
    s = nf[str(sd)]; th, C, ac, aW = theta(s['y'], s['e1'], 'half' in mode); damp = math.exp(-sd*(M+1))
    nc = n0['c']+damp*ac; nZ = n0['Z']+damp*aW/RHO; a = (m1-sh)*Z.wl; g = 1/(2*a)+1/a**2
    C0 = math.exp(RHO*nf['0']['e1']/2); Ybar = nf['0']['y1'] if 'dE' in mode else n0['Y']; D0 = RHO/2*C0*Ybar; Ds = RHO/2*C*(nf[str(sd)]['y1'] if 'dE' in mode else s['y']); Om = C*C/RHO+2*C*Ds*s['y']/RHO
    near = g*(nc*nc/RHO + nc*D0*n0['Y']/RHO) + D0*nZ/a
    return (near + math.exp(-sd*sh)*Om + Z.XA*math.exp(-sd*(m1-Z.Mb))*Om)*Z.UP
def least(mode, m0min=61):
    for M in range(91, 141, 2):
        best = None
        for m0 in range(m0min, M, 2):
            dd = min(((direct(M, m0+2, sd, sh, mode), sd, sh) for sd in sigs for sh in range(10, max(11, m0-Z.Mb-8))), default=None)
            if dd is None or dd[0] > 0.99: continue
            for sg in sigs:
                for tau in (TAUS if 'lin' not in mode else [1.0]):
                    dm = rows(M, m0, sg, tau, mode); Zm = max(Z.ZA+dm, Z.Zhi+dm, dd[0], Z.Zom+Z.rows(M, 0, sg)/Z.wl)
                    if best is None or Zm < best[0]: best = (Zm, (sg, round(tau, 3), m0, dd[1], dd[2]))
        if best and best[0] < 0.99:
            # closure: Lemma 2 with C, R
            R = Z.R0 + Z.rows(M, 0, best[1][0]); r = 2*R/(1-best[0]); C = Z.Cm()
            if R + (best[0]-1)*r + C*r*r/2 < 0 and best[0] + C*r < 1: return M, best
for mode in ('base', 'half', 'lin', 'lin+half', 'lin+half+dE'):
    print(mode, 'free m0:', least(mode), flush=True)
