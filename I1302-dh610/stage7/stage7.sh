#!/bin/bash
# #1302 stage 7: W160 again with a node at 0.992, then the walk on from it, every second point (README.md here).
set -u
B=$HOME/Source/raw-1302/I1302-dh610
R=$B/stage7
S6=$B/stage6/walk
S4=$B/stage4/walk
HP=$HOME/Source/t5-1302s7/hp
PY=$HOME/Source/venv-prab-L/bin/python
N="nice -n 10 taskset -c 2-19"
FLAGS="--tol 1e-26 --it_max 8 --chord_from 1e-5 --chord_max 30 --gate_calls 3 --gate_F 1e-3"
export OPENBLAS_NUM_THREADS=1
log() { echo "$(date -u '+%F %T') $*" >> $R/stage7.log; }
stop() { log "STOP: $*"; exit 1; }
want() { # RC NAME COMMAND...: run, log, stop unless the exit code is RC
  w=$1; n=$2; shift 2
  $N $PY "$@" > $R/$n.out 2>&1; rc=$?
  log "$n rc $rc (want $w): $(tail -1 $R/$n.out | cut -c1-200)"
  [ $rc = $w ] || stop "$n"
}
cd $HP || exit 1
log "code $(git -C $HP rev-parse --short=8 HEAD), kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)'); load $(cut -d' ' -f1-3 /proc/loadavg)"
(cd $B && sha256sum -c stage7/SHA256SUMS > stage7/sha.out 2>&1) || stop "an input's sha256"
want 0 selftest i1302/walk_s3.py --selftest
for m in lead p3 tail; do want 1 selftest_$m i1302/walk_s3.py --selftest --mutate $m; done
want 1 tail_w160_old i1302/series_tail.py $S6/w160s6_D3.005906_M384.npz
want 0 tail_w126 i1302/series_tail.py $S4/w126s4r_D3.006969_M320.npz
want 1 tail_reach i1302/series_tail.py $S4/w126s4r_D3.006969_M320.npz --mutate reach
for w in 160:3.005906 158:3.005969 156:3.006031; do
  n=${w%%:*}; d=${w#*:}
  want 0 node_w$n i1302/last_node.py $S6/w${n}s6_D${d}_M384.npz $R/R_w${n}_D${d}_M384.npz --x 0.992 --threads 18
done
want 1 node_shift i1302/last_node.py $S6/w160s6_D3.005906_M384.npz $R/shift.npz --x 0.992 --threads 18 --mutate shift
SEED=$R/w160s7_D3.005906_M384
log "start the seed, W160 on 22 nodes"
$N timeout 8h $PY -u i1153/pilot.py $R/R_w160_D3.005906_M384.npz $R --threads 18 $FLAGS --tag w160s7 > $R/w160s7.out 2>&1; rc=$?
log "seed rc $rc: $(tail -1 $R/w160s7.out | cut -c1-220)"
[ $rc = 0 ] || stop "the seed"
want 0 tail_seed i1302/series_tail.py $SEED.npz
mkdir -p $R/walk
log "start the walk"
$N $PY -u i1302/walk_s3.py --seed_k 189 --seed_state $SEED --history $S6/points.csv \
  --history_states $R/R_w158_D3.005969_M384,$R/R_w156_D3.006031_M384 --stride 2 --M 384 --p3 5e-7 --tag s7 --out $R/walk \
  --k_end 151 --lanes 1 --lead 1 --start_max 5e-3 --threads 18 --cap_h 10 >> $R/walk/walk.out 2>&1; rc=$?
log "walk rc $rc: $(tail -1 $R/walk/walk.log)"
