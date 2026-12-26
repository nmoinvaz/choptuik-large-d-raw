# go4.sh: test 3 of --hold again, the constraint held to 1e-11, which says more about the weak directions than the equations do
cd ~/Source/out-rt3low/s4c64/h; T=~/Source/out-rt3low/h7.sh
bash $T $PWD ../../rth2 w8.5_64.rts n8.5_64 200 400 170 1e-5 --curve=1e-14 --tol=1e-6 --tau_c=1e-11
