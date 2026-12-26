# lane11.sh: factors anew when x has left their range, on what the older rule lost: solution 3 at D 8.2, 7.6 and 8.5 on 64 points, solution 4 at D 10
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; mkdir -p anew
run() { local n=$1 s=$2; shift 2; local t=$(date +%s); nice -n 8 ./rtl4 newton $s anew/$n.rts --kc=120 --ks=240 --tau_c=1e-9 --tol=1e-8 --fast=1 --pass=1e-4 --iter=14 "$@" > anew/$n.log 2>&1
  local rc=$?; echo "$n rc $rc $(( $(date +%s) - t )) s | $(tail -1 anew/$n.log | cut -c1-260)" >> anew/all.log; }
F=rtwalk/s3/fine64; N=1e-12,1e-19,1e-26
run s4_10_48 rtwalk/s4/M48/pre_10.rts --weak=130 --noise=$N
run 7.6 $F/start_7.6.rts --weak=160 --noise=$N
run s4_10_64 s4t/pre10.rts --weak=160 --noise=$N
run 8.2 $F/start_8.2.rts --weak=160 --noise=$N
echo "END $(date -u +%T)" >> anew/all.log
