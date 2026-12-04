#!/usr/bin/env bash
# #1153 P2 and P3 on dh610: the tilted-chart Newton solves at D 3.0430 and then 3.0425, each at M 320 and then M 384, one
# after the other, each from the converged tilted state of the D above (same M) with Delta from the series (M512 sum,
# I1153-mac/p3/pilot_predictions.csv). 10 threads at nice 10, one systemd unit each with a 6 h cap. The chain stops at the
# first solve that does not converge. Run as: systemd-run --user --unit=i1153p23 bash run_p23.sh
set -u
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
run() {  # unit, state, D, Delta0
  u=$1; st=$2; D=$3; d0=$4
  systemd-run --user --wait --collect --unit="$u" -p RuntimeMaxSec=21600 bash -lc \
    "cd ~/Source/choptuik-1153/hp && source ~/Source/venv-1153/bin/activate && nice -n 10 python3 i1153/pilot.py $RAW/$st $RAW --D $D --Delta0 $d0 --threads 10 > $RAW/$u.out 2>&1; echo \$? > $RAW/$u.rc"
  if [ "$(cat $RAW/$u.rc 2>/dev/null)" != 0 ]; then
    echo "$u did not converge ($(date -u '+%Y-%m-%d %H:%M') UTC)" > $RAW/p23_stopped.txt
    exit 1
  fi
}
run i1153p2-d30430-m320 pilot_D3.043150_M320.npz 3.0430 2.430367360516
run i1153p2-d30430-m384 pilot_D3.043150_M384.npz 3.0430 2.430367360516
run i1153p2-d30425-m320 pilot_D3.0430_M320.npz 3.0425 2.426271035955
run i1153p2-d30425-m384 pilot_D3.0430_M384.npz 3.0425 2.426271035955
