#!/usr/bin/env bash
# #1153 (t5, 5 Dec): the D 3.030 start at A 1.45e-3 and at A 2.5e-3, before the step's first call (--it_max 0: no Newton call).
# (a1) the start on Z1's plan as it stands; (a2) Z1 replanned at its own plan (tag p5xr, the amended rule), then (a3) the start on it;
# (b1) Z1 replanned onto A 2.5e-3 (tag p5xa, the file chain_q.py --A_last reuses), then (b2) the start on it.
# Run as: bash <this file> Z1.npz Z2.npz Z3.npz   (Delta0 from the M 512 series, series_at.py, control passing)
set -u
Z1=$1; Z2=$2; Z3=$3
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
HP=$HOME/Source/choptuik-1153/hp
D0=2.313268307356
cd $HP && source ~/Source/venv-1153/bin/activate
P="nice -n 10 python3 i1153/pilot.py"
S="--D 3.030 --Delta0 $D0 --prev $Z2 --prev2 $Z3 --it_max 0 --start_max 0.4 --threads 10"
$P $Z1 $RAW $S --tag probe030a > $RAW/probe030a_D3.0300.out 2>&1; echo $? > $RAW/probe030a_D3.0300.rc
$P $Z1 $RAW --replan --tol 1e-12 --tag p5xr --threads 10 > $RAW/p5xr_D3.0325.out 2>&1; echo $? > $RAW/p5xr_D3.0325.rc
$P $RAW/p5xr_D3.0325_M320.npz $RAW $S --tag probe030c > $RAW/probe030c_D3.0300.out 2>&1; echo $? > $RAW/probe030c_D3.0300.rc
$P $Z1 $RAW --replan --it_max 0 --A 2.5e-3 --tag p5xa --threads 10 > $RAW/p5xa_D3.0325.out 2>&1; echo $? > $RAW/p5xa_D3.0325.rc
$P $RAW/p5xa_D3.0325_M320_fail.npz $RAW $S --A 2.5e-3 --tag probe030b > $RAW/probe030b_D3.0300.out 2>&1; echo $? > $RAW/probe030b_D3.0300.rc
