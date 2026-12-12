#!/bin/bash
# #1153 nullvec runs on dh610 (t5's hc 2026-12-12 21:39 UTC), one at a time; stops at the first nonzero exit. Log: run.out
O=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/nullvec
S=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/cont384/states
M320=$HOME/Source/choptuik-large-d-raw-push/I1153-macm3/nh/nh_D3.0180_M320.npz
source $HOME/Source/venv-1153/bin/activate
export OPENBLAS_NUM_THREADS=10
cd $HOME/Source/choptuik-nullvec/hp || exit 1
run() { # name state its [extra]
  local name=$1 st=$2 its=$3; shift 3
  echo "$(date -u '+%F %T') UTC $name start (rev $(git rev-parse --short=8 HEAD))" >> $O/run.out
  nice -n 10 python3 -u i1153/nullvec.py $st $O/$name.json --its $its --threads 10 "$@" > $O/$name.out 2>&1
  local rc=$?
  echo "$(date -u '+%F %T') UTC $name end rc $rc" >> $O/run.out
  return $rc
}
run plant_D3.0180_M320 $M320 3 --mutate=plant && grep -q found $O/plant_D3.0180_M320.out && \
run nv_D3.0180_M320 $M320 6 && \
run nv_D3.0193_M384 $S/nh_D3.0193_M384.npz 6 && \
run nv_D3.0202_M384 $S/nh_D3.0202_M384.npz 6
echo "$(date -u '+%F %T') UTC chain end rc $?" >> $O/run.out
