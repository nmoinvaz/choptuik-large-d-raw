# lane3.sh EXE: tests of --fast and --kick on 48 points, one after another on 4 threads. Known: solution 3, D 7 5.54674060276 (staged solve in full
# double-double), D 9.1 4.24558266859 and D 7.9 4.86553542901 (series); solution 4, D 10 4.588931518657 (series)
cd ~/Source/out-rt3low; mkdir -p kick; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; E=$1
run() { local n=$1 s=$2; shift 2; local t=$(date +%s); nice -n 8 $E newton $s kick/$n.rts --kc=120 --ks=240 --weak=130 --iter=6 --tau_c=1e-9 --pass=1e-8 --tol=1e-8 "$@" > kick/$n.log 2>&1
  local rc=$?; echo "$n rc $rc $(( $(date +%s) - t )) s $(tail -1 kick/$n.log | cut -c1-330)" >> kick/all.log; }
N=1e-12,1e-16,1e-19,1e-22
run fast7 rtwalk/s3/M48/pre_7.rts --fast=1 --noise=$N
run fastkick9.1 n9/9.1.rts --fast=1 --noise=$N --kick=1e-5
run fastkick7.9 n9/7.9.rts --fast=1 --noise=$N --kick=1e-5
run q9.1 n9/9.1.rts --fast=1 --prec=q --kt=60 --plan_tol=1e-42 --kc=160 --noise=$N,1e-26 --kick=1e-5
run qs4_10 rtwalk/s4/M48/pre_10.rts --fast=1 --prec=q --kt=60 --plan_tol=1e-42 --kc=160 --noise=$N,1e-25,1e-28,1e-31
echo "END $(date -u +%T)" >> kick/all.log
