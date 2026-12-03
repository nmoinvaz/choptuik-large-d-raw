#!/bin/bash
# #1156 stage 2, follow-up (b): the width-0.5 bisections at dx 1e-4 under #358's driver unchanged (--tol=1e-13),
# nice 10, each with t5's 7 h cap: the driver's --cap=24600 and a hard alarm at 25200 s.
#   s2b.sh PY dh170   D 24.07972 at 6 threads (dh170-fedora, beside two runners at one process each)
#   s2b.sh PY m3      the D 24.07972 dx 1e-4 vacuum guard at 3 threads (beside (a)), then, once (a) has ended,
#                     D 30.068824 at 4 threads (macbook-air-m3)
{
PY=$1 MODE=$2
cd "$HOME/Source/i1156-probe/stage2/s2b" || exit 1
EV=../code/p358_evolve_v4.py
echo "s2b $MODE start $(date -u '+%Y-%m-%d %H:%M:%S') on $(hostname)"
shasum -a 256 ../code/ell_collapse_dd.py ../matter_dd/ell_collapse.py "$EV" 2>/dev/null || sha256sum ../code/ell_collapse_dd.py ../matter_dd/ell_collapse.py "$EV"
job() {  # n prefix threads
  NUMBA_NUM_THREADS=$3 perl -e 'alarm shift; exec @ARGV or die' 25200 nice -n 10 "$PY" "$EV" ../matter_dd "$1" "$2" \
    --dx=0.0001 --width=0.5 --tol=1e-13 --cap=24600 > "$2.log" 2>&1
  echo "$2 exit $? $(date -u +%H:%M:%S)"
}
if [ "$MODE" = dh170 ]; then
  job 22.079720 s2b_D24.0797_dx0.0001_w0.5 6
elif [ "$MODE" = m3 ]; then
  p=g_D24.0797_dx0.0001
  NUMBA_NUM_THREADS=3 perl -e 'alarm shift; exec @ARGV or die' 3600 nice -n 10 "$PY" "$EV" ../matter_dd 22.079720 "$p" \
    --dx=0.0001 --single=1e-10 > "$p.log" 2>&1
  echo "$p exit $? $(date -u +%H:%M:%S)"
  n=0
  until grep -q "s2a end" ../s2a.out 2>/dev/null || [ $n -ge 120 ]; do sleep 60; n=$((n + 1)); done
  grep -q "s2a end" ../s2a.out || { echo "(a) has not ended after 120 min: D 30.07 not started"; exit 1; }
  job 28.068824 s2b_D30.0688_dx0.0001_w0.5 4
fi
echo "s2b $MODE end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
