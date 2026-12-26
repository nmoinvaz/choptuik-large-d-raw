# go7.sh: --hold for solution 4 at D 7.5 on 64 points from the walk's state (period 6.3213059)
cd ~/Source/out-rt3low/s4c64/h; T=~/Source/out-rt3low/h7.sh; N=0.05,0.15,0.25,0.35,0.45,0.55,0.65,0.75,0.84,0.93
../../rtl10 regrid ../../s4sv/7.5.rts w7.5_64.rts --M=64 --nodes=$N --kc=200 --ks=400 > w7.5_64.log 2>&1
bash $T $PWD ../../rth2 w7.5_64.rts p7.5_64 200 400 170 1e-4 --curve=1e-14 --tol=1e-6 --tau_c=1e-10 --pass=1e-5 --noise=1e-12,1e-16,1e-20,1e-22,1e-24,1e-26
