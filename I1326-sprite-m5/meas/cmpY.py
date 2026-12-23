import json, sys
import mpmath as mp
mp.mp.dps=50
def load(f):
    r=json.load(open(f))[0]
    n=int(len(r['Y'])**.5)
    return r,[[mp.mpc(mp.mpf(r['Y'][i*n+j][0]),mp.mpf(r['Y'][i*n+j][1])) for j in range(n)] for i in range(n)]
ref,Yr=load(sys.argv[1])
n=len(Yr)
mx=max(abs(Yr[i][j]) for i in range(n) for j in range(n))
for f in sys.argv[2:]:
    r,Y=load(f)
    d=max(abs(Y[i][j]-Yr[i][j]) for i in range(n) for j in range(n))
    de=max(abs(Y[i][j]-Yr[i][j])/abs(Yr[i][j]) for i in range(n) for j in range(n))
    rowmax=[max(abs(Yr[i][j]) for j in range(n)) for i in range(n)]
    dr=max(abs(Y[i][j]-Yr[i][j])/rowmax[i] for i in range(n) for j in range(n))
    print(f"{f}: max|dY|/max|Y| {float(d/mx):.1e}; per-row {float(dr):.1e}; per-entry {float(de):.1e}")
