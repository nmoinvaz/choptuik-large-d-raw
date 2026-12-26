# cutc.sh: solution 4 at D 8 on 64 points with the cut in the gap below the ordinary directions, so the lone weak one stays with the weak ones
cd ~/Source/out-rt3low/s4c64; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
../rtl9 newton b_8.rts cutc.rts --kc=200 --ks=400 --weak=170 --tau_c=1e-8 --pass=1e-4 --tol=1e-6 --cut=7e-3 --noise=1e-12,1e-16,1e-19 --iter=5 > cutc.log 2>&1; echo "END rc $?" >> cutc.log
