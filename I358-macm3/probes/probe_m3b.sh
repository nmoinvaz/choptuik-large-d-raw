#!/bin/bash
# #358 premise probe on macbook-air-m3: do brackets exist and do evolutions stay finite at D 40.020065 and 60.001952?
# Scan only (no readings), one process at nice 10; p358_evolve_v2.py scans A down to 1e-12.
{
set -u
PY=$HOME/venv-i358/bin/python
W=$HOME/Source/i358-probe
cd "$W/probes" || exit 1
echo "probe b start $(date -u '+%Y-%m-%d %H:%M:%S')"
nice -n 10 "$PY" p358_evolve_v2.py "$W/matter" 38.020065 p358_scan_D40 --dx=4e-4 --scan_only > p358_scan_D40.log 2>&1
echo "scan D40 exit $? $(date -u '+%H:%M:%S')"
nice -n 10 "$PY" p358_evolve_v2.py "$W/matter" 58.001952 p358_scan_D60 --dx=4e-4 --scan_only > p358_scan_D60.log 2>&1
echo "scan D60 exit $? $(date -u '+%H:%M:%S')"
echo "probe b end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
