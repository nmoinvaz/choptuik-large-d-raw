#!/usr/bin/env bash
# #1153 (t5, 5 Dec): the margin's dependence on A. (a) the converged D 3.035 state replanned on the chart with A = 2.5e-3 (--it_max 0: no
# Newton call); (b) the D 3.0325 start from the parabola through 3.035, 3.03875 and 3.040 on that state's plan and chart.
set -u
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
cd $HOME/Source/choptuik-1153/hp && source ~/Source/venv-1153/bin/activate
nice -n 10 python3 i1153/pilot.py $RAW/p5xr_D3.0350_M320.npz $RAW --replan --it_max 0 --A 2.5e-3 --tag probeA035 --threads 2 > $RAW/probeA035_D3.0350.out 2>&1; echo $? > $RAW/probeA035_D3.0350.rc
nice -n 10 python3 i1153/pilot.py $RAW/probeA035_D3.0350_M320_fail.npz $RAW --D 3.0325 --Delta0 2.337698111087 --prev $RAW/p5x_D3.038750_M320.npz --prev2 $RAW/p5sr_D3.0400_M320.npz --it_max 0 --start_max 0.4 --A 2.5e-3 --tag probeA0325 --threads 2 > $RAW/probeA0325_D3.0325.out 2>&1; echo $? > $RAW/probeA0325_D3.0325.rc
