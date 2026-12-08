import numpy as np, sys, json
R="/Users/nathan/Source/choptuik-large-d-raw-push/"
files={"3.04315 x-chart M320":R+"I945-win2/leg/states/lowD343_D3.043150_M320.npz",
       "3.030 old chart M320":R+"I1153-dh610/pilot/p5y_D3.0300_M320.npz",
       "3.028 renode M320":R+"I1153-dh610/march/mq_D3.0280_M320.npz",
       "3.026 renode M320":R+"I1153-dh610/march/mq_D3.0260_M320.npz"}
M=320
for name,f in files.items():
    a=np.load(f,allow_pickle=True); zh=np.asarray(a["zh"]); m=json.loads(str(a["meta"])); K=len(m["nodes"])
    nb=4*(K+1); assert len(zh)==nb*M+1,(len(zh),nb)
    # block 0 odd about theta->theta+pi: full circle f,-f ; coefficients at odd k
    out=[]
    for j in (0,1,2,3):
        f=zh[j*M:(j+1)*M]; par="odd" if j in (0,2,3) else "even"
        full=np.r_[f,-f] if par=="odd" else np.r_[f,f]
        c=np.abs(np.fft.rfft(full))/(2*M)
        out.append((j,[c[k] for k in (193,241,289,313)]))
    # max tail over all blocks at k in 0.85-0.95 M (0.5 period -> k up to M)
    mx=0
    for j in range(nb):
        f=zh[j*M:(j+1)*M]; par="odd" if j in (0,2) or (j>=2 and (j-2)%4 in (0,1)) or j==nb-1 else "even"
        full=np.r_[f,f]; c=np.abs(np.fft.rfft(full))/(2*M)
        mx=max(mx,c[int(.85*M):int(.95*M)+1].max())
    print(name,"K",K,"Delta",repr(zh[-1]))
    for j,v in out: print("  block",j,"|c_k| k=193,241,289,313:",["%.2e"%x for x in v])
