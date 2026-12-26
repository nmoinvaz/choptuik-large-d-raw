# lane17.sh: solution 4 at D 10 (series 4.588931518657) on 64 points with the last node at 0.8: from the series' own state, that result moved by 1e-5, and the start that failed
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
B=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8
run() { local n=$1 s=$2; shift 2; local t=$(date +%s); nice -n 8 ./rtl4 newton $s cone/$n.rts --kc=160 --ks=320 --tau_c=1e-9 --tol=1e-8 --fast=1 --pass=1e-7 --weak=160 --iter=8 --noise=1e-12,1e-19,1e-21,1e-23 --accept=3e-7 "$@" > cone/$n.log 2>&1
  local rc=$?; echo "$n rc $rc $(( $(date +%s) - t )) s | $(tail -1 cone/$n.log | cut -c1-330)" >> cone/s4.log; }
./rtl4 regrid ind/s4_10.rts cone/start_s4_10.rts --M=64 --nodes=$B > cone/regrid_s4.log 2>&1
./rtl4 regrid s4t/pre10.rts cone/start_s4_10p.rts --M=64 --nodes=$B >> cone/regrid_s4.log 2>&1
run s4_10 cone/start_s4_10.rts
run s4_10k cone/s4_10.rts --kick=1e-5
run s4_10p cone/start_s4_10p.rts
echo "END $(date -u +%T)" >> cone/s4.log
