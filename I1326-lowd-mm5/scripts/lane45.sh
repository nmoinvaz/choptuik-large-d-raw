# lane45.sh: solution 4 at D 9 from the start made with the fixed converter (start-dd/9.rts, 14 harmonics): 48 points, 64 points, then the kick test on 64
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
R="--kc=160 --ks=320 --fast=1 --pass=1e-4 --tol=1e-8 --noise=1e-12,1e-19,1e-26"
[ $(df -m /System/Volumes/Data | awk "END{print \$4}") -gt 500 ] || exit 1
/usr/bin/time -l ./rtl6L newton s4d9/9_48.rts s4d9/n48.rts $R --weak=128 --tau_c=1e-9 --iter=8 > s4d9/n48.log 2>&1; echo "END rc $?" >> s4d9/n48.log
/usr/bin/time -l ./rtl6L newton s4d9/9_64.rts s4d9/n64.rts $R --weak=160 --tau_c=1e-11 --iter=12 > s4d9/n64.log 2>&1; echo "END rc $?" >> s4d9/n64.log
./rtl6L newton s4d9/n64.rts s4d9/k64.rts $R --weak=160 --tau_c=1e-11 --iter=12 --kick=1e-5 > s4d9/k64.log 2>&1; echo "END rc $?" >> s4d9/k64.log
