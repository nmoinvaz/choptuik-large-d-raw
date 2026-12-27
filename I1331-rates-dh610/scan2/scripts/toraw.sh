#!/bin/bash
# copies the run's files into the raw push worktree (small files only)
set -e
O=/home/nathan/Source/out-1331rates
R=/home/nathan/Source/raw-1331-push/I1331-rates-dh610
mkdir -p $R/logs $R/states $R/bey $R/scripts $R/ser
cp $O/logs/* $R/logs/
cp $O/states/s20_M24.rts $O/states/s20_M32.rts $O/states/s20_M48.rts $O/states/s20_M64.rts $O/states/n16.2684_M32.rts $O/states/n18.058_M32.rts $R/states/
cp $O/bey/*.bin $R/bey/
cp $O/*.sh $O/*.py $O/forecast.md $O/ctl_modes.csv $R/scripts/
cp $O/ser/guess.py $O/ser/solve_d.py $O/ser/run20.sh $R/ser/
cp $O/ser/work/s2_D20.043653_M25_J160_a0.08.txt $R/ser/
find $R -size +90M
