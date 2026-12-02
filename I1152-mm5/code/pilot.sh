#!/bin/bash
# #1152 stage 1 pilot on mm5: the hardest evolution's time (D 3.02, dx 1e-4, two dispersal runs) and the brackets'
# existence at D 3.02 for both shell widths (dx 4e-4, scan only). Three processes at nice 10.
{
set -u
PY=$HOME/venv-i1152/bin/python
M=$HOME/Source/i1152-code/solver/matter
F=$HOME/Source/raw-i1152/I1152-mm5
cd "$F/pilot" || exit 1
echo "pilot start $(date -u '+%Y-%m-%d %H:%M:%S')"
# numba's cache compiled once before the parallel jobs
nice -n 10 "$PY" "$F/code/s1_evolve.py" "$M" 1.02 warm --dx=4e-4 --max_runs=1 --scan_only > warm.log 2>&1
echo "warm exit $? $(date -u '+%H:%M:%S')"
nice -n 10 "$PY" "$F/code/s1_evolve.py" "$M" 1.02 pilot_D3.02_dx1e-4_w1 --dx=1e-4 --width=1.0 --max_runs=2 --scan_only > pilot_D3.02_dx1e-4_w1.log 2>&1 &
p1=$!
nice -n 10 "$PY" "$F/code/s1_evolve.py" "$M" 1.02 pilot_D3.02_dx4e-4_w1 --dx=4e-4 --width=1.0 --scan_only > pilot_D3.02_dx4e-4_w1.log 2>&1 &
p2=$!
nice -n 10 "$PY" "$F/code/s1_evolve.py" "$M" 1.02 pilot_D3.02_dx4e-4_w0.5 --dx=4e-4 --width=0.5 --scan_only > pilot_D3.02_dx4e-4_w0.5.log 2>&1 &
p3=$!
wait $p1; e1=$?; wait $p2; e2=$?; wait $p3; e3=$?
echo "pilot exits $e1 $e2 $e3 end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
