#!/bin/bash
# dump_thermal.sh RUN: the unified log's "Thermal Budget" lines from 20 min before RUN's start to 1 min after its end,
# into thermal_RUN.txt.gz. run_bench.sh's own dump passed `date '+fmt' -v-20M`, which BSD date rejects, so its files are
# empty; this redoes them after the run has ended. The window is given to log show in local time.
F=$HOME/Source/choptuik-large-d-raw/I1297-macm3/bench
r=$1
t0=$(grep -E " start $r " $F/run_bench.log | tail -n 1 | cut -c1-19)
t1=$(grep -E " end $r " $F/run_bench.log | tail -n 1 | cut -c1-19)
[ -n "$t0" ] && [ -n "$t1" ] || { echo "no start or end of $r in run_bench.log"; exit 1; }
e0=$(date -u -j -f '%Y-%m-%d %H:%M:%S' "$t0" +%s)
e1=$(date -u -j -f '%Y-%m-%d %H:%M:%S' "$t1" +%s)
s=$(date -r $((e0 - 1200)) '+%Y-%m-%d %H:%M:%S')
e=$(date -r $((e1 + 60)) '+%Y-%m-%d %H:%M:%S')
echo "$r: local window $s .. $e (UTC $t0 and $t1 from run_bench.log)"
nice -n 10 /usr/bin/log show --start "$s" --end "$e" --style compact --predicate 'eventMessage CONTAINS "Thermal Budget"' 2>/dev/null | gzip > $F/thermal_$r.txt.gz
echo "$r: $(gzip -dc $F/thermal_$r.txt.gz | grep -c 'Thermal Budget [0-9]*$') budget lines"
