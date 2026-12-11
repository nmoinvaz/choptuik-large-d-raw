# the bounds exactly as enclose uses them on the first box (r ball of half width BOX around the centre), upper ends
import sys, json, importlib.util, os
MODULE=os.environ.get('MODULE','REVIEW_CHECKOUT/solver/proof/implosion_r_enclose.py')
OUT=os.environ.get('OUT','REVIEW_OUT/runs/code_internal_box.json')
BOX=os.environ.get('BOX','1e-14')
spec=importlib.util.spec_from_file_location("enc",MODULE)
enc=importlib.util.module_from_spec(spec); spec.loader.exec_module(enc)
from flint import arb, ctx
from fractions import Fraction
ctx.prec=1024
cen=json.load(open('REVIEW_OUT/runs/centre.json'))
model=enc.Model()
um=enc.ar(Fraction(28,5))
rc=arb(cen['r']).mid(); sc=arb(cen['s']).mid(); w=arb(BOX)
Zr,Zs=arb(rc,w),arb(sc,w)
Rs=enc.ar(Fraction(cen['rs'])); Rs_box=(sc+w).upper(); Rs_box=Rs_box if Rs_box>Rs else Rs
X=enc.D(Zr,1)
m1,m0,_=enc.build_pair(model,X,type('P',(),dict(u_m=Fraction(28,5),NT_s=600,NT_0=500,th_s=enc.ar(100),th_0=enc.ar(1),prec=1024))(),Rs_box,True)
out={}
for nm,m in (("s",m1),("0",m0)):
    b=m.bounds
    out[nm]=dict(JN=m.JN.upper().str(16,radius=False),bounds={k:(v.upper().str(16,radius=False) if hasattr(v,'upper') and hasattr(v,'str') else v) for k,v in b.items()})
B=enc.remainder_B(m1,m0,um,Zr)
out['B']=[B[0].str(16,radius=False),B[1].str(16,radius=False)]
json.dump(out,open(OUT,'w'),indent=1)
print(json.dumps({k:out[k] for k in ('B',)}),{n:out[n]['bounds']['delta'] for n in ('s','0')})
