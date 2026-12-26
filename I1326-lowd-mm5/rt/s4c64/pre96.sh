# pre96.sh: the walk's state at D 8.5 on 96 points, its period held by the prior, the cut in the gap
cd ~/Source/out-rt3low/s4c64/h; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
../../rtl10 newton w8.5_96.rts v8.5_96.rts --kc=240 --ks=480 --weak=250 --tau_c=1e-8 --pass=1e-4 --tol=1e-6 --cut=7e-3 --noise=1e-12,1e-16 --iter=4 > v8.5_96.log 2>&1; echo "END rc $?" >> v8.5_96.log
