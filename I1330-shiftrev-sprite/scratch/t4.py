import numpy as np, sys
sys.path.insert(0,'/home/sprite/outshiftrev/scratch')
import bg as B, tf2
b=B.load('/home/sprite/outshiftrev/states/second_inf.npz'); w=b['w']
for J,Mh in ((46,21),):
    A,mus=tf2.build(b,J,Mh); ev=np.linalg.eigvals(A)
    for cen in (0,w,-w,2*w):
        sel=ev[(abs(ev-1j*cen)<3.0)]; sel=sel[np.argsort(-sel.real)]
        print('near',cen,' '.join(f"{z.real:+.7f}{z.imag-cen:+.7f}j" for z in sel[:9]))
