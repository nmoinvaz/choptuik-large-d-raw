#!/bin/bash
# base_watch.sh : watch the baseline plain build (unit i1122-build-base-plain, 1 job). Hand stop at 25 GB (t5, #1122):
# the build's memory is the sum of the RSS of the unit's processes (its cgroup, so the other jobs on the machine are not
# counted and the page cache is not counted); the unit is stopped above 25 GB, or when MemAvailable falls below 3 GB.
U=i1122-build-base-plain
CG=/sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/app.slice/$U.service
LOG=$HOME/Source/i1122/raw/I1122-dh370/build_base_plain/watch.log
mkdir -p $(dirname $LOG)
peak=0
while :; do
  st=$(systemctl --user is-active $U)
  av=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
  rss=$(ps -o rss= -p $(tr '\n' ',' < $CG/cgroup.procs | sed 's/,$//') 2>/dev/null | awk '{s+=$1}END{print s+0}')
  [ "$rss" -gt "$peak" ] && peak=$rss
  echo "$(date -u +%T) st=$st unit_rss_kB=$rss peak_unit_rss_kB=$peak avail_kB=$av cg_peak_B=$(cat $CG/memory.peak 2>/dev/null)" >> $LOG
  if [ "$st" = active ] && { [ "$rss" -gt 26214400 ] || [ "$av" -lt 3145728 ]; }; then
    systemctl --user stop $U
    echo "$(date -u +%T) HAND STOP: unit rss $rss kB, avail $av kB; peak unit rss $peak kB" | tee -a $LOG
    exit 0
  fi
  [ "$st" = active ] || [ "$st" = activating ] || { echo "$(date -u +%T) unit ended: $st; peak unit rss $peak kB"; exit 0; }
  sleep 3
done
