#!/bin/bash
# #1156 stage 2, phase 1: vacuum guards (A = 1e-10, width 1) from a list "n dx prefix", LANES at a time, nice 10,
# NUMBA_NUM_THREADS threads each (default 1). Stop rule: each guard 3600 s (10800 s at dx 1e-4) by alarm.
#   s2_guards.sh PY LIST LANES
{
PY=$1 LIST=$2 LANES=$3
cd "$HOME/Source/i1156-probe/stage2/runs" || exit 1
export PY EV=../code/p358_evolve_v4.py NUMBA_NUM_THREADS=${NUMBA_NUM_THREADS:-1}
echo "guards start $(date -u '+%Y-%m-%d %H:%M:%S') on $(hostname) threads $NUMBA_NUM_THREADS"
sha256sum ../code/ell_collapse_dd.py ../matter_dd/ell_collapse.py "$EV" "$LIST" 2>/dev/null || shasum -a 256 ../code/ell_collapse_dd.py ../matter_dd/ell_collapse.py "$EV" "$LIST"
xargs -P "$LANES" -L 1 bash -c '
n=$1 dx=$2 p=$3
cap=3600; [ "$dx" = 0.0001 ] && cap=10800
perl -e "alarm shift; exec @ARGV or die" $cap nice -n 10 "$PY" "$EV" ../matter_dd "$n" "$p" --dx="$dx" --single=1e-10 \
  > "$p.log" 2>&1
echo "$p exit $? $(date -u +%H:%M:%S)"' _ < "$LIST"
echo "guards end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
