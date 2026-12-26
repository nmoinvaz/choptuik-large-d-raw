#!/usr/bin/env python3
"""ef_all.py FROM TO STEP PROCS OUT: every STEP-th echo-free solution at D = infinity: r^2 from the phase (ef_ode.py), and the formula's error there."""
import csv, math, sys, time
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, "/tmp/claude-501/n3"); sys.path.insert(0, ".")
import ef_ode as E
from flint import arb, acb, ctx
BETA=["0.910272169339465079930181976466","0.101323447744620130739947839089","-0.0113637368897428237082020732328","0.000183351989358450441437150970355","-0.000376532827074","-0.0000184968184633","-0.0000181039117431"]
TAB=None; SET=dict(K=50,X=70,W=170,order=56,prec=330)
def root(j,B):
    """r^2 of the formula with the numbers B"""
    C=arb(2*j)+arb("1.5"); t=2/C.sqrt()
    b=[arb(v) for v in B]
    for _ in range(200):
        g=4/t**2+t**2/2-C-sum((c*t**(2*k+1) for k,c in enumerate(b)),arb(0)); dg=-8/t**3+t-sum((c*(2*k+1)*t**(2*k) for k,c in enumerate(b)),arb(0)); d=(g/dg).mid(); t=(t-d).mid()
        if abs(d)<arb(2)**(-ctx.prec+30): break
    return ((2/t-t)**2).mid()
def one(j,st=None):
    global TAB
    st=st or SET
    if TAB is None or TAB[0]!=st["K"]: TAB=(st["K"],E.slow(st["K"]))
    ctx.prec=st["prec"]; x=root(j,BETA); 
    for it in range(2):
        s=E.Sol(x,tab=TAB[1],**st); v=(s.phase()-(j-1)).mid()
        # Phi/pi = x/2 + 3/4 + ...: d/dx from the closed part
        r=arb(x).sqrt(); t=((arb(x)+8).sqrt()-r)/2; dt=-t/((arb(x)+8).sqrt())/(2*r); d=((-8/t**3+t)*dt)/2-arb("0.455136")*dt
        x=(x-v/d).mid()
        if abs(v)<arb("1e-12"): break
    f4=root(j,["0.9102721693","0.1013234477","-0.0113637369","0.0001833520"]); f1=2*arb(j)-arb("2.5"); q=f1.sqrt()
    for _ in range(100): q=(f1+arb("1.82052")/q).sqrt().mid()
    r=arb(x).sqrt(); e=lambda y:float((arb(y).sqrt()/r-1).mid())
    return j,x.str(26,radius=False),r.mid().str(22,radius=False),f"{e(q*q):.3e}",f"{e(f4):.3e}",f"{e(root(j,BETA)):.3e}",f"{float(v):.2e}"
if __name__=="__main__":
    a,b,step,procs,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; t0=time.time(); n=0
    with ProcessPoolExecutor(procs) as p, open(out,"w",newline="") as h:
        w=csv.writer(h,lineterminator="\n"); w.writerow(["number","r2","r","old_formula_rel","four_numbers_rel","seven_numbers_rel","phase_residual"])
        for row in p.map(one,range(a,b+1,step),chunksize=8):
            w.writerow(row); n+=1
            if n%200==0: h.flush(); print(row[0],n,round(time.time()-t0),"s",flush=True)
    print("done",n,round(time.time()-t0),"s")
