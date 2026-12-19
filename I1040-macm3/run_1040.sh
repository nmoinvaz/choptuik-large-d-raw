#!/bin/zsh
# #1040's step_timing_check runs on macm3: run_1040.sh TAG REV ARGS...
# runs hp/step_timing_check.py of commit REV (checked out detached in ~/Source/t5-1040) with ARGS at nice 10 in
# ~/Source/venv-1040, writing TAG.log and a line to exits_1040.txt in this folder
set -u
OUT=$(cd "$(dirname "$0")" && pwd)
TAG=$1; REV=$2; shift 2
cd ~/Source/t5-1040 || exit 1
git checkout -q --detach "$REV" || exit 1
source ~/Source/venv-1040/bin/activate
cd hp
# start only on a quiet machine: under 10% of all CPUs busy for 20 s
gate=$(wait-arriba cpu --below 10 --for 20s --timeout 15m 2>&1; echo "gate exit $?")
{
  echo "# $(date -u '+%Y-%m-%d %H:%M:%S') UTC hp worktree $(git rev-parse --short HEAD), python $(command -v python3)"
  echo "# load before: $(uptime | sed 's/.*load averages*: //'); $(echo "$gate" | tr '\n' ' ')"
  echo "# cpu before: $(wait-arriba print 2>&1 | head -1)"
  echo "# cmd: nice -n 10 python3 step_timing_check.py $*"
} > "$OUT/$TAG.log"
nice -n 10 python3 step_timing_check.py "$@" >> "$OUT/$TAG.log" 2>&1
rc=$?
echo "exit $rc" >> "$OUT/$TAG.log"
echo "# load after: $(uptime | sed 's/.*load averages*: //'); cpu $(wait-arriba print 2>&1 | head -1)" >> "$OUT/$TAG.log"
echo "$(date -u '+%Y-%m-%d %H:%M:%S') $TAG rev $(git rev-parse --short HEAD) exit $rc: step_timing_check.py $*" >> "$OUT/exits_1040.txt"
exit $rc
