#!/bin/bash
# #1153 D 3.010875 (t5, 11 Dec 14:55 UTC): kfreeze KF at M 384 on the dense f64 Jacobian (HP_DENSE_M_MAX=384), 8 threads, 5 h cap.
# systemd-run --user --unit=i1153kf346 bash $PWD/run_kf.sh 346     (waits for the plan of kf/kfp_M384_kfKF.npz)
set -u
KF=$1
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.010875; F=$O/kf$KF
PY=$HOME/Source/venv-1153/bin/python3
while [ ! -f $O/kf/kfp_M384_kf$KF.rc ]; do sleep 20; done
[ "$(cat $O/kf/kfp_M384_kf$KF.rc)" = 0 ] || { echo "plan rc $(cat $O/kf/kfp_M384_kf$KF.rc)" > $F/pilot.out; exit 1; }
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
export HP_DENSE_M_MAX=384
echo "$(date -u '+%F %T') UTC kf $KF start, rev $(git rev-parse --short=8 HEAD), threads 8, hard stop in 18000 s" >> $F/pilot.out
timeout 18000 nice -n 10 $PY -u i1153/pilot.py $O/kf/kfp_M384_kf$KF.npz $F --it_max 8 --tag nhkf$KF --threads 8 --start_max 0.4 \
  --min_cut 0 --gate_calls 3 --gate_F 1e-3 --tol 1e-20 --floor_cut 10 >> $F/pilot.out 2>&1
rc=$?
echo "$(date -u '+%F %T') UTC kf $KF end rc $rc" >> $F/pilot.out
echo $rc > $F/pilot.rc
