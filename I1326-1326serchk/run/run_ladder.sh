#!/bin/sh
# M 17, 21, 25 at the order the author's order() gives, then M 25 at J + 30
O=/Users/nathan/Source/out-1326serchk
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd $O/rule4/solver/inner_conv || exit 1
PY=/Users/nathan/Source/venv-1274/bin/python
for n in 6 7 8 9 10 11; do
    nice -n 12 $PY ladder_climb.py ladder $O/lad $n 17,21,25 0 --exe=$O/bin/ladder_newton4 || { echo "failed $n"; continue; }
    J=$(head -1 $O/lad/n${n}_M25.txt | awk '{print $2 + 30}')
    cp $O/lad/n${n}_M25.txt $O/lad/n${n}_J0.txt
    nice -n 12 $PY ladder_climb.py ladder $O/lad $n 25 $J --exe=$O/bin/ladder_newton4 || { echo "failed $n J"; continue; }
    mv $O/lad/n${n}_M25.txt $O/lad/n${n}_M25_J30.txt
    mv $O/lad/n${n}_J0.txt $O/lad/n${n}_M25.txt
    echo "done $n $(date -u +%H:%M)"
done
