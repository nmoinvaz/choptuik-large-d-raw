#!/bin/bash
# #1153: one D of the M 320 march, second version (t5's order of 2026-12-09 evening). Run as:
#   systemd-run --user --unit=i1153m317_<D> -p MemoryAccounting=yes bash run_m317b.sh D "Z1 Z2 Z3" K3
# Cap: 15:00 UTC on 10 Dec. Threads: 10 while a #1235 unit (i1235*) is active, 18 once none is. The wait for 6 GB of MemAvailable
# is a gate before the start; nothing is stopped or killed for memory once a job runs. A restart of a D (thr_watch.sh) skips the
# controls that already ran and resumes the solve from its checkpoint.
set -u
D=$1; Z=$2; K3=$3
LIVE=$HOME/Source/choptuik-large-d-raw
R=$LIVE/I1153-dh610/m317
O=$R/D$D
PY=$HOME/Source/venv-1153/bin/python3
mkdir -p $O
DL=$(cat $R/delta0.txt 2>/dev/null || echo series)   # start Delta: series or quad (t5, 10 Dec)
left=$(( $(date -u -d '2026-12-10 15:00' +%s) - $(date -u +%s) ))
if [ $left -le 0 ]; then echo "cap reached" >> $O/run.out; echo 3 > $O/run.rc; exit 3; fi
rm -f $O/run.rc
echo "$Z $K3" > $O/args.txt
while [ "$(awk '/MemAvailable/ {print int($2/1048576)}' /proc/meminfo)" -lt 6 ]; do
  echo "$(date -u '+%H:%M:%S') UTC waiting: MemAvailable below 6 GB" >> $O/run.out; sleep 60
done
if [ "$(systemctl --user list-units 'i1235*' --state=active --no-legend | wc -l)" -gt 0 ]; then T=10; else T=18; fi
echo "$D $T" > $O/threads_now.txt
cd $HOME/Source/choptuik-1153-renode/hp || exit 1
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC D $D start, rev $(git rev-parse --short=8 HEAD), threads $T, cap left $left s" >> $O/run.out
for mu in sign zero; do
  [ -e $O/m317_${mu}_build.out ] && continue
  nice -n 10 $PY -u i1153/march_rn.py --build $O $Z $D --tag m317_$mu --threads $T --mutate $mu --delta0 $DL --refs $LIVE-push > $O/m317_${mu}_build.out 2>&1
  crc=$?
  echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC control $mu rc $crc (must be 1)" >> $O/run.out
done
timeout $left nice -n 10 $PY -u $R/drive_m317.py $O $Z $D --tag m317 --threads $T --k3 $K3 --margin_min 2.8e-4 --delta0 $DL --refs $LIVE-push >> $O/run.out 2>&1
rc=$?
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC D $D rc $rc" >> $O/run.out
echo $rc > $O/run.rc
