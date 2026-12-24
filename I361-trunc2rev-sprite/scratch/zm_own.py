import json, math
RHO = 41/1024; om = 3.82213590495805008538969537484; wl = om*0.999999
nf = json.load(open('/home/sprite/out361trunc2rev/scratch/norms_own.json')); n0 = json.load(open('/home/sprite/out361trunc2rev/scratch/n0_own.json'))
R0, XA, ZA, Zhi, Zom, Mb = 5.15e-16, 59600.0, 0.5204, 0.5001, 1.2e-4, 31
UP = 1+1e-9
def theta(y, e1, twoC=False):
    C = math.exp(RHO*e1/2); ac = RHO*C*e1*(C if twoC else 1); aW = ac*y + C*y
    return (ac*C*y + C*aW)/RHO + C*C*y/RHO, C, ac, aW
def rows(M, m, sg, tau=None, twoC=False):
    s = nf[str(sg)]
    if tau is None: th = theta(s['y'], s['e1'], twoC)[0]
    else: th = theta(s['y']+tau, s['e1']+s['y1']*tau+tau*tau/2, twoC)[0]/tau
    return (math.exp(-sg*(M+1-m)) + XA*math.exp(-sg*(2*M+2-Mb-m)))*th*UP
def direct(M, m1, sd, sh, twoC=False):
    s = nf[str(sd)]; th, C, ac, aW = theta(s['y'], s['e1'], twoC); damp = math.exp(-sd*(M+1)) if M != math.inf else 0
    nc = n0['c']+damp*ac; nZ = n0['Z']+damp*aW/RHO; a = (m1-sh)*wl; g = 1/(2*a)+1/a**2
    C0 = math.exp(RHO*nf['0']['e1']/2); D0 = RHO/2*C0*n0['Y']; Ds = RHO/2*C*s['y']; Om = C*C/RHO + 2*C*Ds*s['y']/RHO
    near = g*(nc*nc/RHO + nc*D0*n0['Y']/RHO) + D0*nZ/a; tail = math.exp(-sd*sh)*Om; land = XA*math.exp(-sd*(m1-Mb))*Om
    return (near+tail+land)*UP, dict(near=near, N1=g*nc*nc/RHO, N2=g*nc*D0*n0['Y']/RHO, N3=D0*nZ/a, tail=tail, land=land, D0=D0, gain=g, a=a)
def Cm(rb=1e-6):
    best = math.inf
    for r2 in [0.02*(2.5/0.02)**(i/49) for i in range(50)]:
        if not (r2 > 2*rb and r2 < 0.99*om): continue
        k = 1/(1-r2/om); g2 = math.exp(RHO*(n0['E']+n0['Y']*r2+r2*r2/2)/2)
        best = min(best, 4*XA*k*k*g2*g2*(n0['Y']+r2)/RHO/(r2-rb)**2)
    return best
def verdict(M, P=(0.425, 1.0, 101, 0.425, 35), twoC=False):
    sg, tau, m0, sd, sh = P; fin = M != math.inf
    zA = ZA + (rows(M, min(101, m0), sg, tau, twoC) if fin else 0); zH = Zhi + (rows(M, m0, sg, tau, twoC) if fin else 0); zD, pc = direct(M, m0+2, sd, sh, twoC); zO = Zom + (rows(M, 0, sg, None, twoC)/wl if fin else 0)
    Z = max(zA, zH, zD, zO); V = rows(M, 0, sg, None, twoC) if fin else 0; RM = R0 + V; C = Cm(); r = 2*RM/(1-Z)
    left = RM + (Z-1)*r + C*r*r/2; rbig = (1-Z)/(2*C)
    return dict(M=M, zA=zA, zH=zH, zD=zD, zO=zO, Z=Z, RM=RM, VM=V, C=C, r=r, left=left, ZCr=Z+C*r, rbig=rbig, closes=Z < 1 and left < 0 and Z+C*r < 1), pc
if __name__ == '__main__':
    for M in (133, 135, 137, 201, math.inf):
        v, pc = verdict(M); print({k: (f'{x:.5g}' if isinstance(x, float) else x) for k, x in v.items()})
    print({k: f'{x:.4g}' for k, x in pc.items()})
    # least M under the note's P
    for M in range(103, 400, 2):
        v, _ = verdict(M)
        if v['closes']: print('least M with the note P:', M); break
    for M in range(103, 400, 2):
        v, _ = verdict(M, twoC=True)
        if v['closes']: print('with two Chat in a_c, same P:', M); break
