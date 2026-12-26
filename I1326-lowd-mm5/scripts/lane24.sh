# lane24.sh: solution 4 at D 10 on 48 points: a start whose Delta is off by 1e-5 (dd, stages to 1e-19), then the time of one exact Jacobian in quad-double
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; mkdir -p quad
~/.local/bin/wait-arriba log --pattern '^END' --existing --interval 2s --timeout 1h nodes2.log > /dev/null
P=$(ps -axo pid,command | grep -E "[b]ash lane22.sh" | awk '{print $1}'); kill $P; Q=$(ps -axo pid,command | grep "[r]tl4L newton rtwalk/s3/.*sigma/" | awk '{print $1}'); kill $Q
O="--kc=160 --ks=320 --tau_c=1e-9 --weak=130"
date -u +%T > quad/all.log
nice -n 8 ./rtl4 newton tau/s4_10_b.rts quad/off.rts $O --fast=1 --kick=5e-5 --prior=1e-4 --noise=1e-12,1e-19 --pass=1e-7 --tol=1e-7 --iter=6 > quad/off.log 2>&1
echo "off rc $? $(date -u +%T) | $(tail -1 quad/off.log | cut -c1-300)" >> quad/all.log
nice -n 8 ./rtl4 newton quad/off.rts quad/x.rts $O --prec=q --kt=60 --plan_tol=1e-42 --noise=1 --iter=1 > quad/time.log 2>&1
echo "time rc $? $(date -u +%T) | $(grep jacobian quad/time.log | cut -c1-200)" >> quad/all.log
