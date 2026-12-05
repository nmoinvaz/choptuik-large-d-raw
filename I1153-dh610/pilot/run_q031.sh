#!/usr/bin/env bash
# #1153 step 3 (t5, 5 Dec): D 3.031 as a feeder at A 2.5e-3 after the D 3.030 step stopped on its cut rule. One solve from the parabola
# through 3.0325 (on the A 2.5e-3 chart, p5xa, 2103 steps), 3.035 and 3.03875; stops at |F| < 1e-12; same gate (3 calls to 1e-3, 2x cut).
# Run as: systemd-run --user --unit=i1153p5q-d3031-m320 -p RuntimeMaxSec=43200 bash <this file>
P=/home/nathan/Source/choptuik-large-d-raw/I1153-dh610/pilot
cd $HOME/Source/choptuik-1153/hp && source ~/Source/venv-1153/bin/activate
nice -n 10 python3 i1153/pilot.py $P/p5xa_D3.0325_M320_fail.npz $P --D 3.031 --Delta0 2.323165507493 --prev $P/p5xr_D3.0350_M320.npz --prev2 $P/p5x_D3.038750_M320.npz --it_max 12 --tag p5x --threads 10 --start_max 0.4 --tol 1e-12 --min_cut 2 --gate_calls 3 --gate_F 1e-3 --A 2.5e-3 > $P/i1153p5q-d3031-m320.out 2>&1; echo $? > $P/i1153p5q-d3031-m320.rc
