import sys, csv, json, math, io, contextlib, numpy as np
sys.path.insert(0,'solver'); sys.path.insert(0,'solver/proof')
import lowD_beta_resolved as R, lowD_beta_forms as B, lowD_endgame as E
OUT=sys.argv[1]
pred=json.load(open(OUT+'/forecast_pred.json'))
Dn=np.array(pred['D']); en=Dn-3
rows=list(csv.DictReader(open(R.TABLE)))
def make(Fk, yk, path):
    new=[]
    for i,D in enumerate(Dn):
        F=Fk(i); y=yk(i)
        new.append({'D':repr(float(D)),'grid':'stretched','M':'320','Delta':'0','F1':repr(F),'F3_F1':'0','beta':repr(y*math.sqrt(D-3)),
                    'beta_over_sqrt_e':repr(y),'y_err':'2.00e-06','usable':'1','y_err_how':'forecast','source':'forecast'})
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n'); w.writeheader()
        for r in sorted(rows+new,key=lambda r:float(r["D"])): w.writerow(r)
logfit=lambda i: 66.6*math.log(1/en[i])-39.2
# the log law's constant puts it 2.4 above the lowest row; shift to meet the lowest existing row so the step is continuous
shift=289.1568131731138-(66.6*math.log(1/0.00696875)-39.2)
cases={'A: ln fit F1, poly3/30 y':(lambda i:pred['F1']['ln2/30'][i],lambda i:pred['y']['poly3/30'][i]),
       'B: log law F1, S1B y':(lambda i:logfit(i)+shift,lambda i:pred['y']['S1B'][i]),
       'C: ln fit F1, PW1 y':(lambda i:pred['F1']['ln2/30'][i],lambda i:pred['y']['PW1'][i]),
       'D: ln fit F1, poly2/20 y':(lambda i:pred['F1']['ln1/20'][i],lambda i:pred['y']['poly2/20'][i])}
for name,(Fk,yk) in cases.items():
    p=f'{OUT}/fc_{name[0]}.csv'; make(Fk,yk,p)
    print('=====',name)
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf): E.fit(p)
    t=buf.getvalue().splitlines()
    for l in t:
        if l.startswith('reading') or ('D 3.006' in l[:12] and 'q' in l) or 'L + e' in l: print(l)
    with contextlib.redirect_stdout(buf): pass
    d=R.load(p); sc=R.score(d); r=R.rule(sc)
    print('rule:',B.describe(r), ' '.join(f"{f}:Q{sc[f]['Q']:.2f},H{sc[f]['H']:.2f},S{sc[f]['S']:.2f},Z{sc[f]['Z']:.2f}" for f in ('S1B','PW1','S2')))
