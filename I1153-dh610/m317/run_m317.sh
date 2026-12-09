#!/bin/bash
# #1153: one D of the M 320 march (t5's order, 2026-12-09). Run as:
#   systemd-run --user --unit=i1153m317_<D> bash run_m317.sh D "Z1 Z2 Z3" K3
# The cap is 14 h from the first call of 3.017 (cap_start.txt, written by the first run). The wait for 6 GB of free memory is a gate
# before the start: nothing is stopped or killed once a job runs.
set -u
D=$1; Z=$2; K3=$3
LIVE=$HOME/Source/choptuik-large-d-raw
R=$LIVE/I1153-dh610/m317
O=$R/D$D
PY=$HOME/Source/venv-1153/bin/python3
mkdir -p $O
[ -e $R/cap_start.txt ] || date -u +%s > $R/cap_start.txt
left=$(( $(cat $R/cap_start.txt) + 50400 - $(date -u +%s) ))
if [ $left -le 0 ]; then echo "cap reached" >> $O/run.out; echo 3 > $O/run.rc; exit 3; fi
while [ "$(awk '/MemAvailable/ {print int($2/1048576)}' /proc/meminfo)" -lt 6 ]; do
  echo "$(date -u '+%H:%M:%S') UTC waiting: MemAvailable below 6 GB" >> $O/run.out; sleep 60
done
cd $HOME/Source/choptuik-1153-renode/hp || exit 1
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC D $D start, rev $(git rev-parse --short=8 HEAD), cap left $left s" >> $O/run.out
for mu in sign zero; do
  nice -n 10 $PY -u i1153/march_rn.py --build $O $Z $D --tag m317_$mu --threads 10 --mutate $mu --refs $LIVE-push > $O/m317_${mu}_build.out 2>&1
  crc=$?
  echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC control $mu rc $crc (must be 1)" >> $O/run.out
done
timeout $left nice -n 10 $PY -u $R/drive_m317.py $O $Z $D --tag m317 --threads 10 --k3 $K3 --margin_min 2.8e-4 --refs $LIVE-push >> $O/run.out 2>&1
rc=$?
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC D $D rc $rc" >> $O/run.out
echo $rc > $O/run.rc
