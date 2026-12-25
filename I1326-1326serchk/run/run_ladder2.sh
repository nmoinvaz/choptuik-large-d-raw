#!/bin/sh
# the same states at M 29 and 33, then M 33 at J + 30, with the wide build (FL 12, IL 10)
O=/Users/nathan/Source/out-1326serchk
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd $O/rule4/solver/inner_conv || exit 1
PY=/Users/nathan/Source/venv-1274/bin/python
EXE=$O/bin/ladder_newton4w
for n in 6 7 8 9 10 11; do
    J=$(head -1 $O/lad/n${n}_M17.txt | awk '{print $2}')
    if [ $n -ge 10 ]; then nice -n 12 $PY ladder_climb.py ladder $O/lad $n 25,29,33 $J --exe=$EXE || { echo "failed $n"; continue; }
    else nice -n 12 $PY ladder_climb.py ladder $O/lad $n 29,33 $J --exe=$EXE || { echo "failed $n"; continue; }; fi
    cp $O/lad/n${n}_M33.txt $O/lad/n${n}_J0.txt
    if nice -n 12 $PY ladder_climb.py ladder $O/lad $n 33 $((J + 30)) --exe=$EXE; then mv $O/lad/n${n}_M33.txt $O/lad/n${n}_M33_J30.txt; else echo "failed $n J"; fi
    cp $O/lad/n${n}_J0.txt $O/lad/n${n}_M33.txt; cp $O/lad/n${n}_J0.txt $O/lad/n${n}.txt
    echo "done $n $(date -u +%H:%M)"
done
