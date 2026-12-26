# lane18.sh: solution 4 at D 10 on 64 points: first the strong directions with the last node at 0.9, then all stages with it at 0.8, and that result moved by 1e-5
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
B=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8
run() { local n=$1 s=$2; shift 2; local t=$(date +%s); nice -n 8 ./rtl4 newton $s cone/$n.rts --kc=160 --ks=320 --tau_c=1e-9 --tol=1e-8 --fast=1 --pass=1e-7 --weak=160 "$@" > cone/$n.log 2>&1
  local rc=$?; echo "$n rc $rc $(( $(date +%s) - t )) s | $(tail -1 cone/$n.log | cut -c1-330)" >> cone/s4b.log; }
./rtl4 regrid ind/s4_10.rts cone/start_a.rts --M=64 --nodes=$B,0.9 > cone/regrid_s4b.log 2>&1
run a cone/start_a.rts --noise=1e-12 --iter=3 --accept=1e-5
[ -f cone/a.rts ] || exit 1
./rtl4 regrid cone/a.rts cone/start_b.rts --M=64 --nodes=$B >> cone/regrid_s4b.log 2>&1
run b cone/start_b.rts --iter=8 --noise=1e-12,1e-19,1e-21,1e-23 --accept=3e-7
run c cone/b.rts --iter=8 --noise=1e-12,1e-19,1e-21,1e-23 --accept=3e-7 --kick=1e-5
echo "END $(date -u +%T)" >> cone/s4b.log
