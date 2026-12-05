#!/usr/bin/env bash
# #1153 diagnostic after the cut at call 3 of the second 3.030 attempt: the last iterate on its own plan at A 2.5e-3, no Newton call.
# Run as: systemd-run --user --unit=i1153p5qp-d3030b-m320 bash <this file>
set -u
P=/home/nathan/Source/choptuik-large-d-raw/I1153-dh610/pilot
cd $HOME/Source/choptuik-1153/hp && source ~/Source/venv-1153/bin/activate
nice -n 10 python3 i1153/pilot.py $P/p5x_D3.0300_M320_fail.npz $P --replan --it_max 0 --A 2.5e-3 --tag p5xp --threads 10 > $P/i1153p5qp-d3030b-m320.out 2>&1; echo $? > $P/i1153p5qp-d3030b-m320.rc
