# pull the code's internal numbers (read-only use of the module under review)
import sys, json, importlib.util, os
MODULE=os.environ.get('MODULE','REVIEW_CHECKOUT/solver/proof/implosion_r_enclose.py')
OUT=os.environ.get('OUT','REVIEW_OUT/runs/code_internal.json')
spec=importlib.util.spec_from_file_location("enc",MODULE)
enc=importlib.util.module_from_spec(spec); spec.loader.exec_module(enc)
from flint import arb, ctx
from fractions import Fraction
ctx.prec=1024
model=enc.Model()
rc=arb("1.079404393314556919795892437350991368813").mid()
um=enc.ar(Fraction(28,5))
m1=enc.side_s(model,enc.D(rc,1),600,um,enc.ar(100),bounds=True)
m0=enc.side_0(model,enc.D(rc,1),500,enc.ar(Fraction("0.036")),enc.ar(1),bounds=True)
out={}
for nm,m in (("s",m1),("0",m0)):
    b=m.bounds
    out[nm]=dict(mu=m.mu.v.str(40,radius=False),nu=m.nu.v.str(40,radius=False),
      J=[[m.J[i][j].v.str(30,radius=False) for j in range(2)] for i in range(2)],
      JN=m.JN.str(16,radius=False),
      bounds={k:(v.str(16,radius=False) if hasattr(v,'str') else v) for k,v in b.items()},
      xeq=[x.v.str(40,radius=False) for x in m.x_eq],
      a=[[ (m.Y[0][j].v.str(60,radius=False),m.Y[1][j].v.str(60,radius=False)) for j in (1,2,3,10,100,300,500)]],
      )
B=enc.remainder_B(m1,m0,um,None)
out['B']=[B[0].str(16,radius=False),B[1].str(16,radius=False)]
json.dump(out,open(OUT,'w'),indent=1)
