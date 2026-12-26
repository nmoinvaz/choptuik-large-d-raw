# lane21.sh: solution 4 at D 10 on 48 points, exact factors: from the state converged at 1e-23 on to 1e-26 and 1e-28
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
run() { local n=$1 s=$2; shift 2; local t=$(date +%s); nice -n 8 ./rtl4 newton $s cone/$n.rts --kc=160 --ks=320 --tau_c=1e-9 --tol=1e-8 --weak=130 --iter=8 "$@" > cone/$n.log 2>&1
  local rc=$?; echo "$n rc $rc $(( $(date +%s) - t )) s | $(tail -1 cone/$n.log | cut -c1-330)" >> cone/full_all.log; }
run s4f26 cone/s4full.rts --noise=1e-26
run s4f28 cone/s4f26.rts --noise=1e-28
echo "END21 $(date -u +%T)" >> cone/full_all.log
