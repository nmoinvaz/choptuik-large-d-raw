#!/bin/bash
# #1156 stage 2, follow-up (b) on dh170-fedora, restarted with t5's 8.5 h cap: D 24.07972, width 0.5, dx 1e-4, under
# #358's driver unchanged (--tol=1e-13), 6 threads beside two runners, nice 10; the driver's --cap=30000 and a hard
# alarm at 30600 s. The 7 h run of s2b.sh (stopped after under a minute) is in s2b/stopped_7h_cap/.
#   s2b_dh170.sh PY
{
PY=$1
cd "$HOME/Source/i1156-probe/stage2/s2b" || exit 1
EV=../code/p358_evolve_v4.py
echo "s2b dh170 (8.5 h cap) start $(date -u '+%Y-%m-%d %H:%M:%S') on $(hostname)"
sha256sum ../code/ell_collapse_dd.py ../matter_dd/ell_collapse.py "$EV"
p=s2b_D24.0797_dx0.0001_w0.5
NUMBA_NUM_THREADS=6 perl -e 'alarm shift; exec @ARGV or die' 30600 nice -n 10 "$PY" "$EV" ../matter_dd 22.079720 "$p" \
  --dx=0.0001 --width=0.5 --tol=1e-13 --cap=30000 > "$p.log" 2>&1
echo "$p exit $? $(date -u +%H:%M:%S)"
echo "s2b dh170 end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
