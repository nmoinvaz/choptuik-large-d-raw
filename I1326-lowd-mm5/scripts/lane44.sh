# lane44.sh: solution 4 at D 9 on 64 points: from i9.rts to finer stages, 1e-29, in double-double
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
[ $(df -m /System/Volumes/Data | awk "END{print \$4}") -gt 500 ] && ./rtl6L newton s4d9/i9.rts s4d9/deep.rts --kc=160 --ks=320 --weak=160 --fast=1 --tau_c=1e-11 --plan_tol=1e-32 --pass=1e-6 --tol=1e-8 --noise=1e-26,1e-28,1e-29 --iter=12 > s4d9/deep.log 2>&1; echo "END rc $?" >> s4d9/deep.log
