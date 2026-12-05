#!/usr/bin/env bash
# #1153 step 3, the last D at M 320 (t5, 5 Dec): D 3.030 at A 2.5e-3 from the parabola through 3.0325, 3.035 and 3.03875, to 1e-28,
# then one replan (chain_q.py --A_last; the Z1 replan onto A 2.5e-3 is p5xa_D3.0325_M320, made by run_probe030.sh).
# Run as: systemd-run --user --unit=i1153p5qd-d3030-m320 -p RuntimeMaxSec=61200 bash <this file>
P=/home/nathan/Source/choptuik-large-d-raw/I1153-dh610/pilot; RAW=/home/nathan/Source/choptuik-large-d-raw
cd $HOME/Source/choptuik-1153/hp && source ~/Source/venv-1153/bin/activate
nice -n 10 python3 i1153/chain_q.py $RAW I1153-dh610/pilot $P/p5x_D3.0325_M320.npz $P/p5xr_D3.0350_M320.npz $P/p5x_D3.038750_M320.npz 3.030 --tag p5x --threads 10 --A_last 2.5e-3 --refs $HOME/Source/choptuik-large-d-raw-push --k3 9.58e5 > $P/i1153p5qd-d3030-m320.out 2>&1; echo $? > $P/i1153p5qd-d3030-m320.rc
