# go6.sh: test 3 of --hold again, each stage held until its steps are below 5e-6
cd ~/Source/out-rt3low/s4c64/h; T=~/Source/out-rt3low/h7.sh
bash $T $PWD ../../rth2 w8.5_64.rts p8.5_64 200 400 170 1e-5 --curve=1e-14 --tol=1e-6 --tau_c=1e-11 --pass=1e-6 --noise=1e-12,1e-16,1e-20,1e-22,1e-24,1e-26,1e-28
