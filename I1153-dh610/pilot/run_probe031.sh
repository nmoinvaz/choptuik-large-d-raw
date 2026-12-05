#!/usr/bin/env bash
# #1153: after the D 3.030 solve stopped on its cut rule (call 1: |F| 0.133 -> 0.116, lam 0.125), the start of two nearer targets from the
# parabola through 3.0325 (replanned onto A 2.5e-3, 2103 steps), 3.035 and 3.03875 (--it_max 0: no Newton call). Delta0 from series_at.py.
set -u
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
cd $HOME/Source/choptuik-1153/hp && source ~/Source/venv-1153/bin/activate
Z1=$RAW/p5xa_D3.0325_M320_fail.npz; Z2=$RAW/p5xr_D3.0350_M320.npz; Z3=$RAW/p5x_D3.038750_M320.npz
nice -n 10 python3 i1153/pilot.py $Z1 $RAW --D 3.031 --Delta0 2.323165507493 --prev $Z2 --prev2 $Z3 --it_max 0 --start_max 0.4 --A 2.5e-3 --tag probe031 --threads 10 > $RAW/probe031_D3.0310.out 2>&1; echo $? > $RAW/probe031_D3.0310.rc
nice -n 10 python3 i1153/pilot.py $Z1 $RAW --D 3.0315 --Delta0 2.328050678329 --prev $Z2 --prev2 $Z3 --it_max 0 --start_max 0.4 --A 2.5e-3 --tag probe0315 --threads 10 > $RAW/probe0315_D3.0315.out 2>&1; echo $? > $RAW/probe0315_D3.0315.rc
