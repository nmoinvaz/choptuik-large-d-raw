#!/bin/bash
# t5's hc of 05:36 UTC 13 Dec: native release build of main b9064340b into ~/Source/venv-main, started when junk C has ended (unit i1153junkhold
# inactive) and with nothing else beside seed 1. CARGO_BUILD_JOBS=8, nice 10. Logs the time and the peak RSS (largest process by /usr/bin/time,
# the build's cgroup by 30 s samples). systemd-run --user --unit=i1153mainbuild bash build_main.sh
set -u
export PATH=$HOME/.cargo/bin:$HOME/.local/bin:$PATH
O=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/frontier
W=$HOME/Source/choptuik-main
V=$HOME/Source/venv-main
log() { echo "$(date -u '+%F %T') UTC $*" >> $O/main_build.out; }
while [ "$(systemctl --user is-active i1153junkhold)" = active ]; do sleep 15; done
log "build start, worktree $(git -C $W rev-parse --short=9 HEAD), threads 8 jobs, nice 10, junk C ended"
( while sleep 30; do
    echo "$(date -u '+%F %T') cgroup $(awk '{printf "%.2f GB", $1/1e9}' /sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/app.slice/i1153mainbuild.service/memory.current 2>/dev/null) avail $(free -g | awk '/Mem:/{print $7}') GB"
  done ) >> $O/main_build_rss.log &
SAMP=$!
source $V/bin/activate
cd $W/hp || exit 1
CARGO_BUILD_JOBS=8 nice -n 10 /usr/bin/time -v bash build.sh > $O/main_build_cmd.out 2> $O/main_build_time.out
rc=$?
kill $SAMP 2>/dev/null
log "build rc $rc"
grep -E 'Elapsed|Maximum resident' $O/main_build_time.out >> $O/main_build.out
python -c 'import hpkernel, multidouble; print(hpkernel.__file__, hpkernel.isa(), multidouble.isa())' >> $O/main_build.out 2>&1
exit $rc
