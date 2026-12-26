# go8.sh: test 3 of --hold: solution 4 at D 8.5 from the walk at 5.4476268, 64 points, double-double factors under a quad-double residual
cd ~/Source/out-rt3low/s4c64/h; T=~/Source/out-rt3low/h7.sh
bash $T $PWD ../../rth3 w8.5_64.rts q8.5_64 200 400 170 1e-5 --curve=1e-14 --tol=1e-7 --tau_c=1e-11 --pass=1e-5 --prec=q --dd=1 --plan_tol=1e-40 --kt=52 --noise=1e-12,1e-16,1e-20,1e-24,1e-28,1e-32
