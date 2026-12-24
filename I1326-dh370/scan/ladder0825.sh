#!/bin/bash
R=~/Source/rawpush.1326d/I1326-dh370/scan/full/lift; V=~/Source/venv-1326m/bin/python; cd ~/Source/out-1326d
mkdir -p $R/rg035_M64_k13_D8.25
HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 nice -n 10 $V -u ~/Source/choptuik-1326h/hp/form_s.py regrid $R/M64_k13_D8.25/jump_s_D8.2500.npz $R/rg035_M64_k13_D8.25 --x 0.035 --kc 330 --threads 4 > logs/regrid_rg035_M64_k13_D8.25.log 2>&1 || exit 1
S=$R/rg035_M64_k13_D8.25/jump_s_D8.2500_x0.035.npz
KC=330 bash rchain.sh 8.25 64 $S 13 4 $R/M64_knone_D9/jump_s_D9.0000.npz,$R/M64_knone_rs_D8.5c600/jump_s_D8.5000.npz 21 29 37 45 none
