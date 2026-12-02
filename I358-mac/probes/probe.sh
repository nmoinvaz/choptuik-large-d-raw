#!/bin/bash
# #358 probe on the Mac, two processes at nice 10. Process 1: the D 14 control (known DSS), a full bisection at dx 4e-4.
# Process 2: scan-only timings and brackets at D 20.043653 and 30.068824 (no readings), then the D 4 control's full
# bisection with the scale proxy. Stop rule: --cap 1500 s per bisection; scans stop at the first collapse.
{
set -u
PY=/Users/nathan/venv-i1021nb/bin/python
M=/Users/nathan/Source/choptuik-359/solver/matter
P=$(cd "$(dirname "$0")" && pwd)
cd "$P" || exit 1
echo "probe start $(date -u '+%Y-%m-%d %H:%M:%S')"
( nice -n 10 "$PY" p358_evolve.py "$M" 12 p358_D14 --dx=4e-4 --width=1.0 --tol=1e-13 --cap=1500 > p358_D14.log 2>&1
  echo "D14 exit $? $(date -u '+%H:%M:%S')" ) &
( nice -n 10 "$PY" p358_evolve.py "$M" 18.043653 p358_scan_D20 --dx=4e-4 --scan_only > p358_scan_D20.log 2>&1
  echo "scan D20 exit $? $(date -u '+%H:%M:%S')"
  nice -n 10 "$PY" p358_evolve.py "$M" 28.068824 p358_scan_D30 --dx=4e-4 --scan_only > p358_scan_D30.log 2>&1
  echo "scan D30 exit $? $(date -u '+%H:%M:%S')"
  nice -n 10 "$PY" p358_evolve.py "$M" 2 p358_D4 --dx=4e-4 --width=1.0 --tol=1e-13 --cap=1500 > p358_D4.log 2>&1
  echo "D4 exit $? $(date -u '+%H:%M:%S')" ) &
wait
echo "probe end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
