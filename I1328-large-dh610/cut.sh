#!/bin/bash
# cut.sh BIN NAME START OUT ARGS: one solve without the weak directions, its log in log/cut_NAME.log with time, memory and exit code
cd ~/Source/out-1328d; export RAYON_NUM_THREADS=${T:-4}
b=$1 n=$2 s=$3 o=$4; shift 4
{ echo "$(date -u '+%F %T') rtshoot-$b newton $s $o $*"; nice -n 10 /usr/bin/time -f "%e s elapsed, %U s of CPU, peak %M KB" bin/rtshoot-$b newton $s $o "$@"; r=$?; echo "rc $r $(date -u +%T)"; } > log/cut_$n.log 2>&1
cat log/cut_$n.log; exit $r
