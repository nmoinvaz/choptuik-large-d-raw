# go9.sh: --hold for solution 4 at D 7.5 on 64 points from the walk's state (period 6.3213059), the held row turned before each Jacobian
cd ~/Source/out-rt3low/s4c64/h; T=~/Source/out-rt3low/h7.sh
bash $T $PWD ../../rth3 w7.5_64.rts q7.5_64 200 400 170 1e-4 --curve=1e-14 --tol=1e-7 --tau_c=1e-11 --pass=1e-5 --noise=1e-12,1e-16,1e-20,1e-22,1e-24,1e-26,1e-28
