#!/bin/bash
# #1235 on dh610: hp at 63076f18, native release build (fat LTO) into venv-1235. Peak memory is read from the unit's cgroup.
cd /home/nathan/Source/choptuik-1235/hp || exit 1
source /home/nathan/Source/venv-1235/bin/activate
export CARGO_BUILD_JOBS=8
T0=$(date -u +%s)
echo "build start $(date -u '+%F %T') UTC, code $(git rev-parse --short=8 HEAD)"
CG=/sys/fs/cgroup$(cut -d: -f3 /proc/self/cgroup)
( while true; do echo "$(date -u '+%F %T') cg_cur_kb $(( $(cat $CG/memory.current) / 1024 )) cg_peak_kb $(( $(cat $CG/memory.peak 2>/dev/null || echo 0) / 1024 ))"; sleep 60; done ) > /home/nathan/Source/choptuik-large-d-raw/I1235-dh610/build/mem_build.log &
W=$!
nice -n 10 ./build.sh
RC=$?
kill $W
echo "$(( $(date -u +%s) - T0 )) s, rc $RC" > /home/nathan/Source/choptuik-large-d-raw/I1235-dh610/build/wall_build.txt
echo "build end $(date -u '+%F %T') UTC rc $RC"
exit $RC
