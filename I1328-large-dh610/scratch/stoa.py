"""form S npz -> form A npz (dd), through hp/form_s.py form_a_dd"""
import sys,json,numpy as np
sys.path.insert(0,'/home/nathan/Source/choptuik-1328d/hp')
import form_s
for f,o in zip(sys.argv[1::2],sys.argv[2::2]):
    d=np.load(f,allow_pickle=True); m=json.loads(str(d['meta']))
    z8=np.array([d[k] for k in ('zh','zl','z2','z3','z4','z5','z6','z7')])
    h,l=form_s.form_a_dd(z8,m,40)
    m={k:m[k] for k in ('D','D_str','M','nodes','kt','kc','ks')}; m['source']=f
    np.savez(o,zh=h,zl=l,meta=json.dumps(m)); print(o,len(h))
