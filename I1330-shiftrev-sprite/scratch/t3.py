import numpy as np, sys
sys.path.insert(0,'/home/sprite/outshiftrev/scratch')
import bg as B, tf2
b=B.load('/home/sprite/outshiftrev/states/second_inf.npz')
for J,Mh in ((20,11),(30,13),(40,15)):
    A,mus=tf2.build(b,J,Mh); ev=np.linalg.eigvals(A)
    sel=ev[(abs(ev.real)<4)&(abs(ev.imag)<2.2)]; sel=sel[np.argsort(-sel.real)]
    print(J,Mh,len(ev)); print(' '.join(f"{z.real:+.5f}{z.imag:+.5f}j" for z in sel[:14]))
