#!/bin/bash
# #1156 stage 2, phase 2: bisections from a list "n dx width cap prefix" (i1156_s2_verdict.py guards' output, split
# by machine), LANES at a time, nice 10, NUMBA_NUM_THREADS threads each (default 1). #358's driver unchanged,
# --tol=1e-13 and the job's --cap; stop rule: the driver's cap, and an alarm 600 s past it.
#   s2_jobs.sh PY LIST LANES
{
PY=$1 LIST=$2 LANES=$3
cd "$HOME/Source/i1156-probe/stage2/runs" || exit 1
export PY EV=../code/p358_evolve_v4.py NUMBA_NUM_THREADS=${NUMBA_NUM_THREADS:-1}
echo "jobs start $(date -u '+%Y-%m-%d %H:%M:%S') on $(hostname) threads $NUMBA_NUM_THREADS"
sha256sum ../code/ell_collapse_dd.py ../matter_dd/ell_collapse.py "$EV" "$LIST" 2>/dev/null || shasum -a 256 ../code/ell_collapse_dd.py ../matter_dd/ell_collapse.py "$EV" "$LIST"
xargs -P "$LANES" -L 1 bash -c '
n=$1 dx=$2 w=$3 cap=$4 p=$5
echo "$p start $(date -u +%H:%M:%S)"
perl -e "alarm shift; exec @ARGV or die" $((cap + 600)) nice -n 10 "$PY" "$EV" ../matter_dd "$n" "$p" --dx="$dx" \
  --width="$w" --tol=1e-13 --cap="$cap" > "$p.log" 2>&1
echo "$p exit $? $(date -u +%H:%M:%S)"' _ < "$LIST"
echo "jobs end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
