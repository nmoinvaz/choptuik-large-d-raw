#!/usr/bin/env bash
# #1153 step 3, D 3.030 at M 320, third start: the second attempt's fail state (cut at call 3, |F| 1.49e-7) as a new solve at A 2.5e-3 (t5, 5 Dec 14:50 UTC).
# Same rules (2x cut per call, margin, no larger A), to 1e-28; then one replan at A 2.5e-3. The A of each result is read back from its json.
# Run as: systemd-run --user --unit=i1153p5q-d3030c-m320 -p RuntimeMaxSec=43200 bash <this file>
set -u
P=/home/nathan/Source/choptuik-large-d-raw/I1153-dh610/pilot
cd $HOME/Source/choptuik-1153/hp && source ~/Source/venv-1153/bin/activate
nice -n 10 python3 i1153/pilot.py $P/p5x_D3.0300_M320_fail.npz $P --it_max 12 --tag p5y --threads 10 --min_cut 2 --gate_calls 3 --gate_F 1e-3 --A 2.5e-3 > $P/i1153p5q-d3030c-m320.out 2>&1; rc=$?; echo $rc > $P/i1153p5q-d3030c-m320.rc
[ $rc = 0 ] || exit 1
[ "$(jq -r .A $P/p5y_D3.0300_M320.json)" = 0.0025 ] || { echo "the solve ran at another A" > $P/i1153p5q-d3030c-m320-stopped.txt; exit 1; }
nice -n 10 python3 i1153/pilot.py $P/p5y_D3.0300_M320.npz $P --replan --tag p5yr --threads 10 --A 2.5e-3 > $P/i1153p5q-d3030c-m320-replan.out 2>&1; echo $? > $P/i1153p5q-d3030c-m320-replan.rc
[ "$(jq -r .A $P/p5yr_D3.0300_M320.json)" = 0.0025 ] || echo "the replan ran at another A" > $P/i1153p5q-d3030c-m320-stopped.txt
