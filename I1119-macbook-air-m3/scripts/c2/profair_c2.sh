#!/bin/bash
# profair_c2.sh LIST (cut 2: waits for the c2 build, runs in hp_c2/hp): memory profiles on macbook-air-m3 (#1119 steps 3 and 4), one at a time; the macOS twin of prof370.sh.
# Each line of LIST: tag|name|expected peak GB|script args[|NAME=VALUE ...], with {S} the state directory and {OUT} = raw/out/<name> in
# the args; tag picks the kernel site_<tag>. A run starts when the memory pressure level is 1 and the free memory (free, inactive and
# speculative pages) is at least the expected peak + 4 GB, checked every 30 s for at most 3 h (then the run is skipped). Alert-only: a
# run is never stopped from here; a sampler logs pressure, free GB and the CPU speed limit every 5 s, and an ALERT file appears at
# pressure level 4 (red), when I stop the run by hand. The python is t58's venv under ~/Source/i1122, run only, never modified.
R=$HOME/Source/i1119
PY=$HOME/Source/i1122/venv/bin/python
LOG=$R/raw/status_prof.log
export PATH=$HOME/.cargo/bin:/opt/homebrew/bin:$PATH PYTHONDONTWRITEBYTECODE=1
mkdir -p $R/raw/out
say() { echo "$(date -u '+%F %H:%M:%S') $*" >> $LOG; }
free_gb() { vm_stat | awk '/page size/{ps=$8} /Pages free/{f=$3} /Pages inactive/{i=$3} /Pages speculative/{s=$3} END{printf "%.1f", (f+i+s)*ps/1073741824}'; }
while [ ! -e $R/raw/build_c2_done.txt ]; do
  [ -e $R/raw/build_c2/exit.txt ] && ! grep -q '^exit 0' $R/raw/build_c2/exit.txt && { say 'build_c2 failed'; exit 1; }
  sleep 30
done
while IFS='|' read -r tag name gate args envv; do
  case "$tag" in ''|'#'*) continue;; esac
  t0=$(date +%s); start=0
  while [ $(( $(date +%s) - t0 )) -lt 10800 ]; do
    pl=$(sysctl -n kern.memorystatus_vm_pressure_level); a=$(free_gb)
    if [ "$pl" = 1 ] && awk -v a=$a -v g=$gate 'BEGIN{exit !(a >= g + 4)}'; then start=1; break; fi
    sleep 30
  done
  [ $start = 1 ] || { say "prof $name skipped: waited 3 h (pressure $pl, free $(free_gb) GB)"; continue; }
  OUT=$R/raw/out/$name
  args=${args//\{S\}/$R/state}; args=${args//\{OUT\}/$OUT}
  ( while :; do pl=$(sysctl -n kern.memorystatus_vm_pressure_level)
      echo "$(date -u +%H:%M:%S) $(free_gb) pressure $pl $(pmset -g therm 2>&1 | grep -E 'CPU_Speed_Limit' | tr -d ' ')"
      [ "$pl" -ge 4 ] && echo "ALERT $name pressure $pl at $(date -u +%H:%M:%S)" >> $R/raw/ALERT
      sleep 5; done > $OUT.avail.log ) &
  SAMP=$!
  cd $R/hp_c2/hp
  s0=$(date +%s); a0=$(free_gb)
  env -u HP_HORIZON_RELAXED $envv PYTHONPATH=$R/site_$tag /usr/bin/time -l -o $OUT.time.txt nice -n 10 $PY -X utf8 $R/$args > $OUT.txt 2> $OUT.err.txt
  rc=$?
  kill $SAMP 2>/dev/null
  rss=$(awk '/maximum resident set size/{printf "%.2f", $1/1073741824}' $OUT.time.txt)
  amin=$(awk '{print $2}' $OUT.avail.log | sort -n | head -1)
  say "prof $name exit $rc $(( $(date +%s) - s0 )) s, max RSS $rss GB, free at start $a0 GB, lowest $amin GB"
done < "$1"
say "prof list $(basename $1) done"
