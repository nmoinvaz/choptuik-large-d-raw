#!/bin/bash
# prof370.sh LIST: memory profiles on dh370, one at a time. Each line of LIST: tag|name|expected peak GB|script args[|NAME=VALUE], with {S} the
# state directory and {OUT} = raw/out/<name> in the args. A run starts when no i1124-* unit is active and the available memory
# is at least the expected peak + 4 GB (checked every 30 s for at most 3 h; then the run is skipped). Alert-only: the run is
# never stopped from here; a sampler logs the available memory every 5 s and an ALERT file appears under 3 GB.
R=$HOME/Source/i1119
PY=$R/venv/bin/python
LOG=$R/raw/status_prof.log
mkdir -p $R/raw/out
say() { echo "$(date -u '+%F %H:%M:%S') $*" >> $LOG; }
avail() { awk '/MemAvailable/{printf "%.1f", $2/1048576}' /proc/meminfo; }
while IFS='|' read -r tag name gate args envv; do
  case "$tag" in ''|'#'*) continue;; esac
  t0=$(date +%s); start=0
  while [ $(( $(date +%s) - t0 )) -lt 10800 ]; do
    busy=$(systemctl --user list-units --state=running --no-legend 'i1124*' | wc -l)
    a=$(avail)
    if [ "$busy" = 0 ] && awk -v a=$a -v g=$gate 'BEGIN{exit !(a >= g + 4)}'; then start=1; break; fi
    sleep 30
  done
  [ $start = 1 ] || { say "prof $name skipped: waited 3 h (available $(avail) GB, i1124 units $busy)"; continue; }
  OUT=$R/raw/out/$name
  args=${args//\{S\}/$R/state}; args=${args//\{OUT\}/$OUT}
  ( while :; do echo "$(date -u +%H:%M:%S) $(awk '/MemAvailable/{printf "%.2f", $2/1048576}' /proc/meminfo)"; sleep 5; done > $OUT.avail.log ) &
  SAMP=$!
  ( while :; do v=$(awk '/MemAvailable/{print ($2 < 3145728)}' /proc/meminfo); [ "$v" = 1 ] && echo "ALERT $name available under 3 GB at $(date -u +%H:%M:%S)" >> $R/raw/ALERT; sleep 2; done ) &
  WATCH=$!
  cd $R/hp_mem/hp
  s0=$(date +%s); a0=$(avail)
  env -u HP_HORIZON_RELAXED $envv PYTHONPATH=$R/site_$tag:$R/site_md /usr/bin/time -v -o $OUT.time.txt nice -n 10 $PY -X utf8 $R/$args > $OUT.txt 2> $OUT.err.txt
  rc=$?
  kill $SAMP $WATCH 2>/dev/null
  rss=$(awk '/Maximum resident/{printf "%.2f", $6/1048576}' $OUT.time.txt)
  amin=$(awk '{print $2}' $OUT.avail.log | sort -n | head -1)
  say "prof $name exit $rc $(( $(date +%s) - s0 )) s, max RSS $rss GB, available at start $a0 GB, lowest $amin GB"
done < "$1"
say "prof list $(basename $1) done"
