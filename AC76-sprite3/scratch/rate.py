import sys; sys.path.insert(0,'/home/sprite/wac76/solver/harmony/nlw')
import mpmath as mp
import nlw_ss as S
mp.mp.dps=30
pr=S.Prob(mp.mpf(7),2,1,300)
for re in (0.1, 5.0, 25.0):
    prev=None; un=0; ys=[mp.mpf(k)/10 for k in range(0,301)]
    ph=[]
    for y in ys:
        v=pr.E(mp.mpc(re,y)); a=mp.arg(v)
        if prev is not None:
            da=a-prev
            while da>mp.pi: da-=2*mp.pi
            while da<-mp.pi: da+=2*mp.pi
            un+=da
        prev=a
        ph.append(un)
    print('Re',re,'unwrapped phase change over Im 0..30 (step 0.1):',mp.nstr(un,6),' => rate per unit Im', mp.nstr(un/30,4), ' phase at Im=10,20,30:',[mp.nstr(ph[i],5) for i in (100,200,300)])
