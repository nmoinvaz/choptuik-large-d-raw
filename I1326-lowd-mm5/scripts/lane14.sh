# lane14.sh: solution 4 at D 10 on 48 points (series 4.588931518657): the failed start with a wider prior, and the series' own state, also moved by 1e-5
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
run() { local n=$1 s=$2; shift 2; local t=$(date +%s); nice -n 8 ./rtl2 newton $s tau/$n.rts --ks=240 --tol=1e-8 --fast=1 --pass=1e-9 --weak=130 --kc=160 "$@" > tau/$n.log 2>&1
  local rc=$?; echo "$n rc $rc $(( $(date +%s) - t )) s | $(tail -1 tau/$n.log | cut -c1-260)" >> tau/all.log; }
run s4_10_p3 rtwalk/s4/M48/pre_10.rts --noise=1e-12,1e-19 --tau_c=1e-11 --prior=1e-3 --iter=8
./rtl2 regrid ind/s4_10.rts tau/s4_10_48.rts --M=48 --nodes=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9 > tau/regrid.log 2>&1
run s4_10_seed tau/s4_10_48.rts --noise=1e-12,1e-19 --tau_c=1e-11 --iter=6
run s4_10_kick tau/s4_10_seed.rts --noise=1e-12,1e-19 --tau_c=1e-11 --iter=6 --kick=1e-5
echo "END $(date -u +%T)" >> tau/all.log
