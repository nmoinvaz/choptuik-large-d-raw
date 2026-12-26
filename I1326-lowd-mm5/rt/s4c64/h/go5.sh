# go5.sh: test 3 of --hold again, the equations taken to 1e-29: at 1e-24 the second weakest direction (sigma 5e-23) was left to the prior
cd ~/Source/out-rt3low/s4c64/h; T=~/Source/out-rt3low/h7.sh
bash $T $PWD ../../rth2 w8.5_64.rts o8.5_64 200 400 170 1e-5 --curve=1e-14 --tol=1e-6 --tau_c=1e-11 --noise=1e-12,1e-16,1e-20,1e-24,1e-27,1e-29
