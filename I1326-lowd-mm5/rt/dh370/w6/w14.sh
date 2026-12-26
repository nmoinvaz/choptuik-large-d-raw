# w14.sh: solution 4 at D 9 on 48 points in quad-double from n48.rts (the new start's double-double state), stages to 1e-34
cd ~/Source/out-rt3start/w6; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1; X=~/Source/out-rt3start/target/quick/rtshoot
timeout 75m $X newton n48.rts q48.rts --kc=160 --ks=320 --tau_c=1e-9 --weak=130 --tol=1e-8 --pass=1e-6 --prec=q --kt=60 --plan_tol=1e-42 --noise=1e-26,1e-30,1e-34 --iter=10 > q48.log 2>&1; echo "END rc $?" >> q48.log
