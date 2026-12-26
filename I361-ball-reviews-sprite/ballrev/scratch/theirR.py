import sys, math
sys.argv=["mode_cut_ball.py","--prec=160"]; sys.path.insert(0,"/home/sprite/wballrev/solver/inner_conv")
import mode_cut_ball as m
from flint import ctx, arb, acb_mat
import review_mode_ball as R
ctx.prec=160
tag=sys.argv[1] if False else None
for J,K in ((30,128),):
    M_mine=R.parse_mat(f"/home/sprite/outballrev/mine/M_J{J}_N41.txt")
    Ms=m.load_chain(f"/home/sprite/outballrev/theirs/J{J}_N41_K{K}",K)
    om=arb("4.1999262223447984803530098978049624016753117826802"); r=(-arb("0.1")*arb.pi()/om).exp()
    for name,M in (("theirs",Ms),("mine",M_mine)):
        Rs=m.BallResolvent(M.mid(), r, verbose=False)
        print(J,name,"sd",Rs.sd,"K0",Rs.K0,"|R| bound",Rs.Rnorm,"epsQ",Rs.epsQ,"radM_fro",m.rad_fro(M))
