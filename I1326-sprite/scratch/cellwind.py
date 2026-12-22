import json, sys, numpy as np
d=json.load(open(sys.argv[1]))
res=sorted(set(round(r[0],3) for r in d)); ims=sorted(set(round(r[1],4) for r in d))
Z={(round(r[0],3),round(r[1],4)):complex(r[2],r[3]) for r in d}
print(len(res),len(ims)); print('re', res)
def ang(a,b): return np.angle(Z[b]/Z[a])
mx=0
for j in range(len(ims)-1):
    row=''
    for i in range(len(res)-1):
        c=[(res[i],ims[j]),(res[i+1],ims[j]),(res[i+1],ims[j+1]),(res[i],ims[j+1])]
        steps=[ang(c[k],c[(k+1)%4]) for k in range(4)]
        mx=max(mx,max(abs(s) for s in steps))
        row+=f'{sum(steps)/(2*np.pi):+.2f} '
    print(f'im {ims[j]:.2f}-{ims[j+1]:.2f}: '+row)
print('max step',mx)
