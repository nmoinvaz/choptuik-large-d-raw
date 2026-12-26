# lane52.sh: solution 4 at D 7 on 64 points, factors in double-double throughout: first with the period kept (prior 1e-5), then free (prior 1e-3)
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; d=s4d7; R="--kc=200 --ks=400 --weak=170 --pass=1e-4"; X=./rtl6L
~/.local/bin/wait-arriba log --pattern "^END" --existing --interval 1s --timeout 1h ~/Source/out-lowd/buildmm.log > /dev/null 2>&1
$X newton $d/r64.rts $d/e64.rts $R --tau_c=1e-8 --tol=1e-6 --noise=1e-12,1e-15,1e-19 --iter=8 > $d/e64.log 2>&1; echo "END rc $?" >> $d/e64.log
$X newton $d/e64.rts $d/f64.rts $R --prior=1e-3 --tau_c=1e-8 --tol=1e-7 --noise=1e-19,1e-23,1e-26,1e-28 --iter=12 > $d/f64.log 2>&1; echo "END rc $?" >> $d/f64.log
