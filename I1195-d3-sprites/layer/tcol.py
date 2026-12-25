import sys,glob,numpy as np
sys.path.insert(0,'/home/sprite/w1195lay/solver/rt')
import rt_d3_layer as L
files=sorted(glob.glob('/home/sprite/in1195lay/*.rts')+glob.glob('/home/sprite/in1195lay/new/*.rts'))
sh={}
for p in files:
    st,delta,rho,out=L.shape_state(p); sh[st['eps']]={o['field']:o for o in out}
import pickle; pickle.dump(sh,open('/home/sprite/out1195lay/shapes.pkl','wb'))
