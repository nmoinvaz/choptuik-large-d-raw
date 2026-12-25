import sys, numpy as np
sys.path.insert(0,'solver/rt'); import rt_shoot as rs
print("eps      mu       Delta    max|d2(0)| max|d4(0)|  w1=max|W|/(eps xi) at .05 | max|s3-s2| at .2 .3 | min over t of (s3-s2) at .2")
for f in sys.argv[1:]:
    h,z=rs.read(f,W=True); z=z.sum(axis=0); M=h["M"]; eps=h["eps"]; K=len(h["nodes"])
    d2,d3,d4=z[:M],z[M:2*M],z[2*M:3*M]
    blk=lambda k:z[3*M+7*M*k:3*M+7*M*(k+1)].reshape(7,M)
    b0,b1,b2=blk(0),blk(1),blk(2)
    print(f"{eps:.4f} {z[-1]:.5f} {4*np.pi*z[-1]+2*np.pi*d3.mean():.5f} {abs(d3).max():.3f} {abs(d4).max():.3f}   {abs(b0[0]).max()/(eps*h['nodes'][0]):.2f}   {abs(b1[3]-b1[1]).max():.3f} {abs(b2[3]-b2[1]).max():.3f}   {np.min(b1[3]-b1[1]):.3f}")
