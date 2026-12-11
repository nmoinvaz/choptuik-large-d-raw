import json, mpmath as mp
mp.mp.dps=130
um=mp.mpf(28)/5
def load(fn):
    S=json.load(open(fn)); return S
def G(S,s,derivs=False):
    A=[[mp.mpf(x) for x in S['A'][i]] for i in range(2)]; A0=[[mp.mpf(x) for x in S['A0'][i]] for i in range(2)]
    qs,Ts=[mp.mpf(x) for x in S['xeq']]; Ts0=mp.mpf(S['xeq0'][1])
    ev=lambda a,u: mp.polyval(a[::-1],u)
    q1=qs+ev(A[0],um); T1=Ts+ev(A[1],um)
    p0=ev(A0[0],s); T0=Ts0+ev(A0[1],s)
    g=(p0-1/q1, T0-T1)
    if not derivs: return g
    d=lambda a,u: mp.polyval([j*a[j] for j in range(1,len(a))][::-1],u)
    return g,(d(A0[0],s),d(A0[1],s))
import sys
Sc=load(sys.argv[1] if len(sys.argv)>1 else 'REVIEW_OUT/runs/my_series_rc.json'); Sh=load(sys.argv[2] if len(sys.argv)>2 else 'REVIEW_OUT/runs/my_series_rc_h.json')
rc=mp.mpf(Sc['r']); rh=mp.mpf(Sh['r'])
rc=mp.mpf("1.079404393314556919795892437350991368813"); rh=mp.mpf("1.079404393314556919795892437350991368813000000001")
sc=mp.mpf(json.load(open('REVIEW_OUT/runs/centre.json'))['s'])
g,(ds1,ds2)=G(Sc,sc,True); gh=G(Sh,sc)
h=rh-rc
dr=((gh[0]-g[0])/h,(gh[1]-g[1])/h)
Jm=mp.matrix([[dr[0],ds1],[dr[1],ds2]])
print("my DG (r,s):",[[mp.nstr(Jm[i,j],8) for j in range(2)] for i in range(2)],"det",mp.nstr(mp.det(Jm),8))
z=mp.matrix([rc,sc]); 
for it in range(3):
    # 2x2 Newton with the s-derivative exact and r-derivative from the difference (held fixed)
    # re-evaluate G only along s at fixed r_c: use linearization around r_c (G(r,s) ~ G(rc,s)+dr*(r-rc))
    zr,zs=z[0],z[1]
    gg=G(Sc,zs); gg=(gg[0]+dr[0]*(zr-rc),gg[1]+dr[1]*(zr-rc))
    gs=G(Sc,zs,True)[1]
    Jm=mp.matrix([[dr[0],gs[0]],[dr[1],gs[1]]])
    dz=mp.lu_solve(Jm,mp.matrix([gg[0],gg[1]]))
    z=z-dz
    print("it",it,"|G|",mp.nstr(max(abs(gg[0]),abs(gg[1])),5),"r*-r_c",mp.nstr(z[0]-rc,12))
rstar=z[0]; sstar=z[1]
print("my r* =",mp.nstr(rstar,75)); print("my s* =",mp.nstr(sstar,45))
lo=mp.mpf("1.079404393314556919795892437350991368812732928625477463267261")
hi=mp.mpf("1.079404393314556919795892437350991368812732928625477463267316")
print("code enclosure lo =",mp.nstr(lo,70)); print("code enclosure hi =",mp.nstr(hi,70))
print("r*-lo =",mp.nstr(rstar-lo,6)," hi-r* =",mp.nstr(hi-rstar,6)," width",mp.nstr(hi-lo,4)," -> inside:",lo<rstar<hi)
mid=(lo+hi)/2
print("r* - mid =",mp.nstr(rstar-mid,6), " in half widths:",mp.nstr((rstar-mid)/((hi-lo)/2),6))
json.dump(dict(rstar=mp.nstr(rstar,100),sstar=mp.nstr(sstar,60)),open(sys.argv[3] if len(sys.argv)>3 else 'REVIEW_OUT/runs/my_rstar.json','w'))
