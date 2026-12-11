#!/bin/bash
# #1153 (t5, 11 Dec 18:51 UTC): kf 346's f64 step again, with its exact directional derivative and line residuals; no exact retry. 8 threads, 3.5 h cap.
# systemd-run --user --unit=i1153kfstep bash $PWD/run_kfstep.sh
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.010875; F=$O/kf346step
PY=$HOME/Source/venv-1153/bin/python3
mkdir -p $F; cd $HOME/Source/choptuik-1153-nh/hp || exit 1
export HP_DENSE_M_MAX=384
echo "$(date -u '+%F %T') UTC kf_step start, rev $(git rev-parse --short=8 HEAD), threads 8, hard stop in 12600 s" >> $F/step.out
timeout 12600 nice -n 10 $PY -u $O/kf_step.py $O/kf/kfp_M384_kf346.npz $F/step --threads 8 >> $F/step.out 2>&1
rc=$?
echo "$(date -u '+%F %T') UTC kf_step end rc $rc" >> $F/step.out
echo $rc > $F/step.rc
