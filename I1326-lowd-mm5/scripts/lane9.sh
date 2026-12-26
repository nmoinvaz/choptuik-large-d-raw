# lane9.sh: solution 4 at D 10 (series 4.588931518657) with the new stages: 64 points in double-double, then the failed 48-point start in quad-double
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
~/.local/bin/wait-arriba log --pattern '^END' --existing --interval 2s --timeout 2h fine.log > /dev/null
run() { local n=$1 s=$2; shift 2; local t=$(date +%s); nice -n 8 ./rtl2 newton $s deep/$n.rts --ks=240 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 --fast=1 "$@" > deep/$n.log 2>&1
  local rc=$?; echo "$n rc $rc $(( $(date +%s) - t )) s | $(tail -1 deep/$n.log | cut -c1-260)" >> deep/all2.log; }
run s4_10_64 s4t/pre10.rts --kc=120 --weak=160 --iter=8 --noise=1e-12,1e-19,1e-26
run s4_10_q rtwalk/s4/M48/pre_10.rts --kc=160 --weak=130 --iter=5 --noise=1e-12,1e-19,1e-26,1e-33 --prec=q --kt=60 --plan_tol=1e-42
echo "END $(date -u +%T)" >> deep/all2.log
