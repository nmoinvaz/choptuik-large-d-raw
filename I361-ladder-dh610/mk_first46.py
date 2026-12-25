import sys, numpy as np, time
sys.path.insert(0, '/home/nathan/Source/choptuik-361s3/solver/inner_conv')
import conv_v
from conv_v import ConvV, newton
t=time.time()
q, y, r, u, at100 = conv_v.first(46.0, 13, 100, 0.07)
print("first D46: R", r, "Delta", 2*np.pi/y[q.n], "A", q.report(y)['A'], time.time()-t)
np.savez('/home/nathan/Source/out-361s3/conv_first_D46_M13_J100.npz', M=q.M, J=q.J, a=q.a, e=q.e, x=y)
