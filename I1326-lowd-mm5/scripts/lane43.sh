# lane43.sh: solution 4 at D 9 on 96 points from the repaired start, as w12.sh on 64 points
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; mkdir -p s4d9
[ $(df -m /System/Volumes/Data | awk "END{print \$4}") -gt 500 ] && ./rtl6L newton s4d9/b256_M96.rts s4d9/m96.rts --kc=160 --ks=320 --weak=224 --fast=1 --tau_c=1e-11 --pass=1e-4 --tol=1e-8 --noise=1e-12,1e-19,1e-26 --iter=12 > s4d9/m96.log 2>&1; echo "END rc $?" >> s4d9/m96.log
