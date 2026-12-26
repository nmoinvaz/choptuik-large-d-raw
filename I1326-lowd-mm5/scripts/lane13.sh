# lane13.sh: the constraint instead of the finest stage: solution 3 at D 9.1 moved by 1e-5 and solution 4 at D 10, both on 48 points, stages to 1e-19 and a small tau_c
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; mkdir -p tau
~/.local/bin/wait-arriba log --pattern '^solution 3 D 4.7 ' --existing --interval 2s --timeout 2h nodes.log > /dev/null
P=$(ps -axo pid,command | grep -E "[l]ane12.sh|[r]t_low7.py nodes" | awk '{print $1}'); kill $P; Q=$(ps -axo pid,command | grep "[r]tl2 newton.*nodes96" | awk '{print $1}'); kill $Q
run() { local n=$1 s=$2; shift 2; local t=$(date +%s); nice -n 8 ./rtl2 newton $s tau/$n.rts --ks=240 --tol=1e-8 --fast=1 --pass=1e-9 --weak=130 --iter=6 "$@" > tau/$n.log 2>&1
  local rc=$?; echo "$n rc $rc $(( $(date +%s) - t )) s | $(tail -1 tau/$n.log | cut -c1-260)" >> tau/all.log; }
run k9.1_t11 rtwalk/s3/M48/9.1.rts --kc=120 --kick=1e-5 --noise=1e-12,1e-19 --tau_c=1e-11
run s4_10_t11 rtwalk/s4/M48/pre_10.rts --kc=160 --noise=1e-12,1e-19 --tau_c=1e-11
run s4_10_t12 rtwalk/s4/M48/pre_10.rts --kc=160 --noise=1e-12,1e-19 --tau_c=1e-12
run k9.1_t12 rtwalk/s3/M48/9.1.rts --kc=120 --kick=1e-5 --noise=1e-12,1e-19 --tau_c=1e-12
echo "END $(date -u +%T)" >> tau/all.log
