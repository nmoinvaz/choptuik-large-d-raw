# w7.sh: solution 4 at D 9 from d9.rts, stages in steps of 10, exact factors
cd ~/Source/out-rt3start/w6; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1; X=~/Source/out-rt3start/target/quick/rtshoot
$X newton d9.rts e9.rts --kc=160 --ks=320 --weak=128 --cut=3e-3 --iter=12 --noise=1e-19,1e-20,1e-21,1e-22,1e-23,1e-24,1e-26 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 > e9.log 2>&1; echo "END rc $?" >> e9.log
$X resid e9.rts --kc=160 --ks=320 > resid_e9.log 2>&1
