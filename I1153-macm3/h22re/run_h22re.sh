#!/bin/bash
cd /Users/nathan/Source/choptuik-1153h22
export PATH=/Users/nathan/Source/venv-1274/bin:$PATH
H=/Users/nathan/Source/choptuik-large-d-raw/I1153-macm3/h22re
IN=/Users/nathan/Source/scratch-1274/h22in

echo "a node_half start $(date -u '+%F %H:%M')"
caffeinate -is nice -n 10 /usr/bin/time -l python3 hp/i1153/node_half.py $IN/nh31125f_D3.011250_M320.npz $H/a/start.npz --side horizon --threads 6 > $H/a/run_nh.out 2>&1
rc=$?
echo "a node_half exit $rc at $(date -u '+%F %H:%M')"
if [ $rc -ne 0 ]; then exit 1; fi

echo "a pilot start $(date -u '+%F %H:%M')"
caffeinate -is nice -n 10 /usr/bin/time -l python3 hp/i1153/pilot.py $H/a/start.npz $H/a --tag re311250h22 --threads 6 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 > $H/a/run_pilot.out 2>&1
rc=$?
echo "a pilot exit $rc at $(date -u '+%F %H:%M')"
if [ $rc -ne 0 ]; then exit 2; fi

echo "b node_half start $(date -u '+%F %H:%M')"
caffeinate -is nice -n 10 /usr/bin/time -l python3 hp/i1153/node_half.py $IN/nh3115f_D3.0115_M320.npz $H/b/start.npz --side horizon --threads 6 > $H/b/run_nh.out 2>&1
rc=$?
echo "b node_half exit $rc at $(date -u '+%F %H:%M')"
if [ $rc -ne 0 ]; then exit 3; fi

echo "b pilot start $(date -u '+%F %H:%M')"
caffeinate -is nice -n 10 /usr/bin/time -l python3 hp/i1153/pilot.py $H/b/start.npz $H/b --tag re31150h22 --threads 6 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 > $H/b/run_pilot.out 2>&1
rc=$?
echo "b pilot exit $rc at $(date -u '+%F %H:%M')"
if [ $rc -ne 0 ]; then exit 4; fi
echo "all done $(date -u '+%F %H:%M')"
