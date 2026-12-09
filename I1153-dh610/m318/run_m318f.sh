#!/usr/bin/env bash
# #1153 D 3.018 at M 320: restart from the floor_cut fail state (t5, 9 Dec 2026), floor_cut off (0), at most 2 calls, no min_cut or gate rule (they would
# stop a call that cuts |F| by less than 2). Run as: systemd-run --user --unit=i1153m318f -p RuntimeMaxSec=10800 bash <this file>
set -u
O=/home/nathan/Source/choptuik-large-d-raw/I1153-dh610/m318
cd $HOME/Source/choptuik-1153-renode/hp && source ~/Source/venv-1153/bin/activate
nice -n 10 python3 -u i1153/pilot.py $O/m318_D3.0180_M320_fail.npz $O --it_max 2 --tag m318f --threads 6 --floor_cut 0 > $O/i1153m318f.out 2>&1
echo $? > $O/i1153m318f.rc
