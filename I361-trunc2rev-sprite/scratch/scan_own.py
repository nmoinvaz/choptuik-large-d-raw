import math, itertools, sys
sys.path.insert(0, '/home/sprite/out361trunc2rev/scratch')
import zm_own as Z
sigs = [float(k) for k in Z.nf if float(k) > 0 and Z.RHO*Z.nf[k]['e1']/2 < 200]
TAUS = (0.05,0.1,0.15,0.2,0.25,0.35,0.5,0.7,1.0,1.5,2.0,3.0,4.0,6.0); SH = list(range(10, 140, 5))
def closes(M, P):
    v, _ = Z.verdict(M, P); return v
best = {}
for M in range(103, 140, 2):
    found = None
    for m0 in range(61, M, 2):
        # D' part first (depends on m0, sd, sh)
        dd = min(((Z.direct(M, m0+2, sd, sh)[0], sd, sh) for sd in sigs if str(sd) in Z.nf for sh in SH if m0+2-sh > Z.Mb+8), default=None)
        if dd is None or dd[0] > 0.97: continue
        for sg, tau in itertools.product(sigs, TAUS):
            if Z.rows(M, 0, sg) > Z.R0: continue
            dm = Z.rows(M, m0, sg, tau)
            Zm = max(Z.ZA + dm, Z.Zhi + dm, dd[0], Z.Zom + Z.rows(M, 0, sg)/Z.wl)
            if found is None or Zm < found[0]: found = (Zm, (sg, tau, m0, dd[1], dd[2]))
    if found: 
        v, _ = Z.verdict(M, found[1]); print(M, round(found[0], 4), found[1], v['closes'], flush=True)
