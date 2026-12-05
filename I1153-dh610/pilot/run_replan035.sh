#!/usr/bin/env bash
# #1153: the D 3.035 feeder state replanned at its own plan (1002 -> 1723 steps, no Newton call: |F| is under 1e-12), then the
# --it_max 0 start probe of D 3.0325 on that plan, from the parabola through 3.035, 3.03875 and 3.040.
set -u
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
cd $HOME/Source/choptuik-1153/hp && source ~/Source/venv-1153/bin/activate
nice -n 10 python3 i1153/pilot.py $RAW/p5x_D3.0350_M320.npz $RAW --replan --tag p5xr --tol 1e-12 --threads 4 > $RAW/p5xr_D3.0350.out 2>&1; echo $? > $RAW/p5xr_D3.0350.rc
nice -n 10 python3 i1153/pilot.py $RAW/p5xr_D3.0350_M320.npz $RAW --D 3.0325 --Delta0 2.337698111087 --prev $RAW/p5x_D3.038750_M320.npz --prev2 $RAW/p5sr_D3.0400_M320.npz --it_max 0 --start_max 0.4 --tag probeqR --threads 4 > $RAW/probeqR_D3.0325.out 2>&1; echo $? > $RAW/probeqR_D3.0325.rc
