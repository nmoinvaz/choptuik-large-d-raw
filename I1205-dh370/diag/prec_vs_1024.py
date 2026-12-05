import sys
sys.path.insert(0,'/home/nathan/Source/choptuik-1205/hp')
import delta_end as de
from flint import ctx
for name in ("A","B"):
    sd=de.SetData(name); y=sd.y_plant("S-11",21); i0=sd.starts[0]
    ref=de.Level(sd.D[i0:],sd.sig[i0:],prec=1024); fr=ref.fits(y[i0:]); ctx.prec=de.PREC
    print("set",name,"reference 1024 bits")
    for prec in (256,384,512,768):
        lv=de.Level(sd.D[i0:],sd.sig[i0:],prec=prec); f=lv.fits(y[i0:]); ctx.prec=de.PREC
        row=[]
        for K in range(8,lv.kmax+1,2):
            if f[K]["u"] is None or fr[K]["u"] is None: row.append((K,None)); continue
            d=max(abs(float((fr[K]["u"][k,0]-f[K]["u"][k,0])/fr[K]["u"][k,0])) for k in range(1,K+1))
            row.append((K,float("%.0e"%d)))
        print(" prec",prec,row)
