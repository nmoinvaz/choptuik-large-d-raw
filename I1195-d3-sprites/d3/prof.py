import sys, numpy as np
sys.path.insert(0,'solver/rt'); import rt_shoot as rs
for D in ["3.003","3.005","3.01","3.02","3.03"]:
    h,z=rs.read(f"/home/sprite/in1195/D{D}.rts"); M=h["M"]; d=float(D); eps=(d-3)**.5
    z=z.sum(axis=0); nodes=h["nodes"]; mu=z[-1]
    base=3*M
    print("D",D,"M",M,"mu",mu,"Delta",4*np.pi*mu+2*np.pi*z[M:2*M].mean())
    for k,x in enumerate(nodes):
        blk=z[base+7*M*k: base+7*M*(k+1)].reshape(7,M)
        w,s2,d2,s3,d3,s4,d4=blk
        print(f" x={x:5.2f} max|W|={eps*abs(w).max():.4f} max|w|={abs(w).max():.2f} max|s3-s2|={abs(s3-s2).max():.2f} min(s3-s2)={np.min(s3-s2):.2f} max s2 {s2.max():.2f}")
