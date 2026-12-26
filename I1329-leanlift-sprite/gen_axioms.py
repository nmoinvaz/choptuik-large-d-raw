import re,sys
sys.argv=[sys.argv[0]]
exec(open('/home/sprite/covstatic.py').read().split("th=[];pv=[]")[0].replace("root=sys.argv[1]; libs=sys.argv[2].split(\",\"); revs=sys.argv[3].split(\",\")","root='/home/sprite/wleanlift'; libs=[]; revs=[]"))
libs="EchoFreeLiftAlg,EchoFreeLiftX,EchoFreeLiftGlue,EchoFreeLiftSol,EchoFreeLift,EchoFreeLiftZero,EchoFreeLiftSmooth,EchoFreeLiftCone,EchoFreeLiftFlat,EchoFreeLiftConv,EchoFreeLiftThm".split(",")
out=[]
for f in libs:
    a,b=decls(f"{root}/lean/DSS/{f}.lean")
    out.append((f,a))
    print(f,len(a))
import json; json.dump(out,open('/home/sprite/outleanlift/thms.json','w'),indent=1)
