import numpy as np, sys
sys.path.insert(0,'/home/sprite/outshiftrev/scratch')
import bg as B, tf2
b=B.load('/home/sprite/outshiftrev/states/second_inf.npz')
for J,Mh in ((40,15),(46,15),(46,21),(46,25)):
    A,mus=tf2.build(b,J,Mh); ev=np.linalg.eigvals(A)
    sel=ev[(abs(ev.real)<4)&(abs(ev.imag)<2.0)]; sel=sel[np.argsort(-sel.real)]
    print(J,Mh,' '.join(f"{z.real:+.8f}{z.imag:+.8f}j" for z in sel[:5]))
