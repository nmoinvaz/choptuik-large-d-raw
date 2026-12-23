import re
from decimal import Decimal as Dc
ref={("32","7"):"4.19587351492863989480529644177755424",("32","8.5"):"3.59846840697303601174742",("32","10"):"3.22621284443050916939335"}
def get(M,D):
    try: t=open(f"logs/lift_M{M}_k13_D{D}.log").read()
    except: return None
    m=re.search(r"converged; Delta ([0-9.]+)",t); top=re.search(r"top harmonic (\S+) relative \((\w+)\)",t); fl=re.findall(r"\|F\| \S+ -> (\S+),",t)
    return (Dc(m.group(1)) if m else None, top.groups() if top else None, fl[-1] if fl else None, "NOT" in t)
for D in ["12","10","8.5","7"]:
    prev=Dc(ref[("32",D)]) if ("32",D) in ref else None
    for M in ["48","64","96"]:
        r=get(M,D)
        if not r: continue
        d,top,F,nc=r
        print("D",D,"M",M,(str(d)[:24] if d else "none"),"shift vs previous %+.3e"%(d-prev) if d and prev else "","top",top,"F",F,"NOTconv" if nc else "")
        if d: prev=d
