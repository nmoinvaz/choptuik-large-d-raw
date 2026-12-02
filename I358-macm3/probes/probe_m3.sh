#!/bin/bash
# #358 premise probes on macbook-air-m3, three processes at nice 10. (1) The D 14 control (known DSS, Delta 2.29245)
# at dx 4e-4; (2) the D 4 control at dx 4e-4; (3) scan-only timings and brackets at D 20.043653 and 30.068824, then the
# D 14 control at dx 2e-4. Stop rule: --cap per bisection (1800 s at dx 4e-4, 3600 s at 2e-4); scans end at a bracket.
{
set -u
PY=$HOME/venv-i358/bin/python
W=$HOME/Source/i358-probe
M=$W/matter
cd "$W/probes" || exit 1
echo "probe start $(date -u '+%Y-%m-%d %H:%M:%S') host $(hostname)"
ev() { nice -n 10 "$PY" p358_evolve.py "$M" "$@"; }
ev 12 p358_D14 --dx=4e-4 --width=1.0 --tol=1e-13 --cap=1800 > warm.log 2>&1 &
p1=$!
/bin/sleep 20  # numba's cache compiled by the first job before the others start
( ev 2 p358_D4 --dx=4e-4 --width=1.0 --tol=1e-13 --cap=1800 > p358_D4.log 2>&1; echo "D4 exit $? $(date -u '+%H:%M:%S')" ) &
( ev 18.043653 p358_scan_D20 --dx=4e-4 --scan_only > p358_scan_D20.log 2>&1; echo "scan D20 exit $? $(date -u '+%H:%M:%S')"
  ev 28.068824 p358_scan_D30 --dx=4e-4 --scan_only > p358_scan_D30.log 2>&1; echo "scan D30 exit $? $(date -u '+%H:%M:%S')"
  ev 12 p358_D14_dx2e-4 --dx=2e-4 --width=1.0 --tol=1e-13 --cap=3600 > p358_D14_dx2e-4.log 2>&1
  echo "D14 dx2e-4 exit $? $(date -u '+%H:%M:%S')" ) &
wait $p1; echo "D14 exit $? $(date -u '+%H:%M:%S')"; mv warm.log p358_D14.log
wait
echo "probe end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
