cd ~/Source/out-rt3low/s4c64; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
../rtl9 newton b_8.rts oneh.rts --kc=200 --ks=400 --weak=170 --tau_c=1e-8 --pass=1e-4 --tol=1e-6 --noise=1e-12,1e-16,1e-19 --iter=1 --harm=31 > oneh.log 2>&1; echo "END rc $?" >> oneh.log
