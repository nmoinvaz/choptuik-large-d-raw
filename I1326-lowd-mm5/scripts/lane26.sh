cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
t=$(date +%s); nice -n 8 ./rtl6L newton rtwalk/s3/M128/3.26.rts.new kc/3.26.rts --kc=240 --ks=240 --weak=288 --fast=1 --iter=5 --noise=1e-12,1e-19,1e-26 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 > kc/3.26.log 2>&1
echo "3.26 rc $? $(( $(date +%s) - t )) s" >> kc/all.log
