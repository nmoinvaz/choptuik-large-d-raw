"""Eigenvalue gap of the sonic Jacobian along the continued EC branch: the two nonzero eigenvalues lam0 < lam1 (a node when both
real of one sign, a focus when complex); the branch ends where they meet."""
import sys, json, glob, csv
sys.path.insert(0,'/home/sprite/wac78b/solver/matter')
import fluid_css_core as fc
from fluid_css_solve import make_par
import mpmath as mp
rows=[]
for f in sys.argv[2:]:
    for l in open(f):
        d=json.loads(l)
        k=d['k']; y=mp.mpf(d['y'])
        p=make_par(k)
        us=fc.sonic_point(arb:=None or (p.sk*__import__('flint').arb(d['y'])).mid(), p)
        J,gD=fc.jac_sonic(us,p)
        Jm=mp.matrix(4,4)
        for i in range(4):
            for j in range(4): Jm[i,j]=fc.to_mp(J[i][j])
        E=mp.eig(Jm,left=False,right=False)
        ev=sorted([complex(e) for e in E if abs(e)>1e-12], key=lambda z:(z.real,z.imag))
        rows.append(dict(k=float(mp.mpf(k)), y=float(y), R0=d['R0'], lam0=ev[0].real, lam0_im=ev[0].imag, lam1=ev[1].real, lam1_im=ev[1].imag,
                         gap=(ev[1]-ev[0]).real, disc=((ev[1]-ev[0])**2).real, wsonic=float(us[0].mid()), Vs=float(us[1].mid())))
with open(sys.argv[1],'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
for r in rows[-12:]: print('k %.8f y %.9f lam0 %.6f lam1 %.6f%+.4fi gap^2 %.4e'%(r['k'],r['y'],r['lam0'],r['lam1'],r['lam1_im'],r['disc']))
