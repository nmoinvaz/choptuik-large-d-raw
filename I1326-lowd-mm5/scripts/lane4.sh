# lane4.sh EXE: how far a start may be off. Kicks of several sizes at solved states of solution 3 on 48 points, in double-double
cd ~/Source/out-rt3low; mkdir -p kick2; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; E=$1
run() { local n=$1 s=$2; shift 2; local t=$(date +%s); nice -n 8 $E newton $s kick2/$n.rts --kc=120 --ks=240 --weak=130 --iter=7 --tau_c=1e-9 --pass=1e-8 --tol=1e-8 --fast=1 "$@" > kick2/$n.log 2>&1
  local rc=$?; echo "$n rc $rc $(( $(date +%s) - t )) s $(grep moved kick2/$n.log | cut -c1-100) | $(tail -1 kick2/$n.log | cut -c1-260)" >> kick2/all.log; }
N=1e-12,1e-16,1e-19,1e-22
run fast7 rtwalk/s3/M48/pre_7.rts --noise=$N
run k9.1_1e-7 n9/9.1.rts --noise=$N --kick=1e-7
run k9.1_1e-6 n9/9.1.rts --noise=$N --kick=1e-6
run k8.5_1e-5 n9/8.5.rts --noise=$N --kick=1e-5
run k7.9_1e-4 n9/7.9.rts --noise=$N --kick=1e-4
echo "END $(date -u +%T)" >> kick2/all.log
