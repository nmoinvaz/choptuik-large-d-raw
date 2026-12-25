#!/bin/bash
# bench_r.sh NAME START ARGS: one timed rtshoot newton on 4 P cores
O=~/Source/out-1328d/bench/$1; mkdir -p $O; S=$2; shift 2; export RAYON_NUM_THREADS=4
{ bash ~/Source/out-1328d/scratch/bench_env.sh; echo "args $*"
nice -n 10 taskset -c 0,2,4,6 /usr/bin/time -f "wall %e cpu %U rss_kb %M" ~/Source/out-1328d/bin/rtshoot-z newton $S $O/end.rts "$@" --dirs=$O/dirs.csv 2>&1 | while IFS= read -r l; do echo "$(date -u +%T.%1N) $l"; done
bash ~/Source/out-1328d/scratch/bench_env.sh; echo end; } > $O/run.log 2>&1
