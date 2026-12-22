import sys, csv, math, numpy as np
sys.path.insert(0,'solver'); sys.path.insert(0,'solver/proof')
import lowD_beta_resolved as R, lowD_beta_forms as B
d=R.load()
rows=[r for r in csv.DictReader(open(R.TABLE)) if r['grid']=='stretched']
D=np.array([float(r['D']) for r in rows]); F1=np.array([float(r['F1']) for r in rows]); y=np.array([float(r['beta_over_sqrt_e']) for r in rows])
o=np.argsort(D); D,F1,y=D[o],F1[o],y[o]
walk=list(csv.DictReader(open('hp/data/stretched_walk.csv')))
newD=[float(r['D']) for r in walk if r['stage']=='5']
newD=np.array(sorted(float(x) for x in newD))
newD=newD[newD<3.00696875-1e-12]
print(len(newD),newD[0],newD[-1])
e=newD-3; w=np.minimum(B.weights(d.e),R.WMAX); allr=np.arange(len(d.e))
yp={}
for form in ("S1B","PW1","S2"):
    f=B.fit(d,form,allr[d.e<=0.1+R.TOL],w); yp[form]=B.predict(f,e)
# local polynomials in sqrt(e) on the lowest rows of the stretched grid
for n,deg in ((20,2),(30,3),(40,3)):
    ee=D[:n]-3; c=np.polyfit(np.sqrt(ee),y[:n],deg); yp[f"poly{deg}/{n}"]=np.polyval(c,np.sqrt(e))
# F1 in ln e
lf={}
for n,deg in ((20,1),(30,2),(40,2),(40,3)):
    ee=D[:n]-3; c=np.polyfit(np.log(ee),F1[:n],deg); lf[f"ln{deg}/{n}"]=np.polyval(c,np.log(e))
for k in (0,len(e)//2,len(e)-1):
    print(f"D {newD[k]:.8f}")
    print("  F1 :", {a:round(float(v[k]),3) for a,v in lf.items()})
    print("  y  :", {a:round(float(v[k]),6) for a,v in yp.items()})
import json
json.dump(dict(D=list(newD),F1={a:list(map(float,v)) for a,v in lf.items()},y={a:list(map(float,v)) for a,v in yp.items()}),open(sys.argv[1],'w'))
