# lane6.sh EXE: stages that go down to 1e-26 at once, a new Jacobian for each step or two, up to 16 of them. 48 points
cd ~/Source/out-rt3low; mkdir -p deep; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; E=$1
~/.local/bin/wait-arriba log --pattern '^END' --existing --interval 2s --timeout 1h kick2/cut.log > /dev/null
run() { local n=$1 s=$2; shift 2; local t=$(date +%s); nice -n 8 $E newton $s deep/$n.rts --kc=120 --ks=240 --weak=130 --iter=16 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 --fast=1 --noise=1e-12,1e-19,1e-26 "$@" > deep/$n.log 2>&1
  local rc=$?; echo "$n rc $rc $(( $(date +%s) - t )) s $(grep moved deep/$n.log | cut -c1-100) | $(tail -1 deep/$n.log | cut -c1-260)" >> deep/all.log; }
run k9.1 n9/9.1.rts --kick=1e-5
run s4_10 rtwalk/s4/M48/pre_10.rts
run up6.85 rtup/s3/M48/pre_6.846715.rts
echo "END $(date -u +%T)" >> deep/all.log
