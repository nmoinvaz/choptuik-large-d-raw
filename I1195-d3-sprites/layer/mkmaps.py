import sys,os,glob,numpy as np
sys.path.insert(0,'/home/sprite/w1195lay/solver/rt')
import rt_d3_layer as L
os.makedirs('/home/sprite/out1195lay/maps',exist_ok=True)
for p in sorted(glob.glob('/home/sprite/in1195lay/*.rts')+glob.glob('/home/sprite/in1195lay/new/*.rts')):
    st=L.state(p)
    F,C=L.fieldmap(st)
    np.savez('/home/sprite/out1195lay/maps/%s.npz'%os.path.basename(p)[:-4],F=F,C=C,eps=st['eps'],mu=st['mu'],xs=L.XS,d0=st['d0'],nodes=st['nodes'],Fn=st['F'])
    print(st['eps'],F.shape,np.abs(F).max(axis=(0,2)).round(2),flush=True)
