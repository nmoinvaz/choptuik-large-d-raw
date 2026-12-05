import numpy as np
exec(open("mdiff.py").read().split("za,_=ld")[0])
mine,_=ld("/Users/nathan/Source/choptuik-large-d-raw-i1153/I1153-macm3/m384/q384_D3.0320_M384.npz")
zd,_=ld(P+"I1153-dh610/pilot/p5y_D3.0300_M320.npz")
za,_=ld(S+"lowD343_D3.043150_M320.npz"); zb,_=ld(S+"lowD343_D3.043150_M384.npz")
kinds=["p1","c0"]+["p","m","a","c"]*K+["m_h","a_h"]
for name,z,M in (("dh610 3.030 M320",zd,320),("mine 3.032 M384",mine,384),("x 3.04315 M320",za,320),("x 3.04315 M384",zb,384)):
    sp=spec(z,M); top=[]
    for j in range(sp.shape[0]):
        for k in range(int(0.6*M),M+1): top.append((sp[j,k],j,k))
    top.sort(reverse=True)
    print(name,"top high-k (|c|, block, kind, k):",[("%.1e"%a,b,kinds[b],k) for a,b,k in top[:6]])
    base=np.median(sp[:,int(0.85*M):int(0.95*M)],axis=0).max()
    print("   smooth envelope at 0.85-0.95 M (median over blocks, max over k): %.1e ; blocks' max at k=0.9M: %.1e"%(base,sp[:,int(0.9*M)].max()))
