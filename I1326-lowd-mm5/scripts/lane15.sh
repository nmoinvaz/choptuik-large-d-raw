# lane15.sh: solution 4 at D 10 on 48 points from the series' own state: tau_c 1e-9 first, 1e-11 from there, then the result moved by 1e-5
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
run() { local n=$1 s=$2; shift 2; local t=$(date +%s); nice -n 8 ./rtl4 newton $s tau/$n.rts --ks=240 --tol=1e-8 --fast=1 --pass=1e-9 --weak=130 --kc=160 --iter=6 "$@" > tau/$n.log 2>&1
  local rc=$?; echo "$n rc $rc $(( $(date +%s) - t )) s | $(tail -1 tau/$n.log | cut -c1-260)" >> tau/all.log; }
run s4_10_a tau/s4_10_48.rts --noise=1e-12,1e-19 --tau_c=1e-9
run s4_10_b tau/s4_10_a.rts --noise=1e-12,1e-19 --tau_c=1e-11
run s4_10_c tau/s4_10_b.rts --noise=1e-12,1e-19 --tau_c=1e-11 --kick=1e-5
echo "END15 $(date -u +%T)" >> tau/all.log
