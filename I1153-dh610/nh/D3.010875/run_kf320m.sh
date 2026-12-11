#!/bin/bash
# #1153 D 3.010875 (t5, 11 Dec 15:00 UTC): M 320 with kfreeze 288 on the dense f64 Jacobian (HP_DENSE_M_MAX=320), 12 threads, 5 h cap,
# started once block_split has ended. systemd-run --user --unit=i1153kf288 bash $PWD/run_kf320m.sh
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.010875; F=$O/kf288m320
PY=$HOME/Source/venv-1153/bin/python3
mkdir -p $F
while [ ! -f $O/block_split_m384.rc ]; do sleep 20; done
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
export HP_DENSE_M_MAX=320
echo "$(date -u '+%F %T') UTC M320 kf 288 start, rev $(git rev-parse --short=8 HEAD), threads 12, hard stop in 18000 s" >> $F/pilot.out
timeout 18000 nice -n 10 $PY -u i1153/pilot.py $O/kf/kfs_M320_kf288.npz $F --it_max 8 --tag nhkf288m320 --threads 12 --start_max 0.4 \
  --min_cut 0 --gate_calls 3 --gate_F 1e-3 --tol 1e-20 --floor_cut 10 >> $F/pilot.out 2>&1
rc=$?
echo "$(date -u '+%F %T') UTC M320 kf 288 end rc $rc" >> $F/pilot.out
echo $rc > $F/pilot.rc
