import sys, time, math
sys.path.insert(0, '/home/sprite/wac24/solver/harmony/stokes')
import embedded_eps_n as E
from flint import arb, ctx
gamma="-1/18"
alpha=E.bgp_alpha(gamma)
n=39
# bracket from the scan: theta in n*pi + (0.0, 0.2)
lo, hi = alpha/(n*math.pi+0.2), alpha/(n*math.pi-0.02)
def run(extra, sfrac, hdiv):
    prec = E.bgp_bits(lo, extra)
    t=time.time()
    e,G = E.refine(E.BGP(gamma), 1, lo, hi, prec, sfrac, hdiv, tolbits=prec-60)
    return e, prec, time.time()-t
res={}
for key in ((220,0.25,3.0),(380,0.15,4.5),(380,0.25,3.0),(220,0.15,3.0),(220,0.25,4.5),(600,0.10,6.0)):
    e,prec,sec = run(*key)
    res[key]=e
    print(key, "prec", prec, e.str(50,radius=False), round(sec,1),"s", flush=True)
ctx.prec=1000
ref=res[(600,0.10,6.0)]
for k,v in res.items():
    d=abs(v-ref)
    print(k, "digits vs ref", float(-(d/ref).log()/math.log(10)) if d!=0 else 999)
