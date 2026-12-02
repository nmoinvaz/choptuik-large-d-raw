#!/bin/bash
# #358 probe, second pass (the scan halves A too): the D 14 control's full bisection at dx 4e-4, then scan-only timings
# at D 20.043653 and 30.068824. One process at nice 10, beside probe.sh's D 4 control. Stop rule: --cap 1500 s.
{
set -u
PY=/Users/nathan/venv-i1021nb/bin/python
M=/Users/nathan/Source/choptuik-359/solver/matter
P=$(cd "$(dirname "$0")" && pwd)
cd "$P" || exit 1
echo "probe2 start $(date -u '+%Y-%m-%d %H:%M:%S')"
nice -n 10 "$PY" p358_evolve.py "$M" 12 p358_D14 --dx=4e-4 --width=1.0 --tol=1e-13 --cap=1500 > p358_D14.log 2>&1
echo "D14 exit $? $(date -u '+%H:%M:%S')"
nice -n 10 "$PY" p358_evolve.py "$M" 18.043653 p358_scan_D20 --dx=4e-4 --scan_only > p358_scan_D20.log 2>&1
echo "scan D20 exit $? $(date -u '+%H:%M:%S')"
nice -n 10 "$PY" p358_evolve.py "$M" 28.068824 p358_scan_D30 --dx=4e-4 --scan_only > p358_scan_D30.log 2>&1
echo "scan D30 exit $? $(date -u '+%H:%M:%S')"
echo "probe2 end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
