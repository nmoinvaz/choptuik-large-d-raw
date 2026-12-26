#!/bin/bash
# gridjob.sh DIR D M J SRCSTATE.txt: one solve of solution 8 at D from a state, one thread; writes DIR/s8_D<D>_M<M>_J<J>.{npz,txt} and a line of DIR/grid.log
DIR=$(realpath $1); D=$2; M=$3; J=$4; SRC=$5
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326s5/bin/python; O=/home/nathan/Source/out-1326s8
cd /home/nathan/Source/choptuik-1326s8/solver/inner_conv || exit 1
B=$DIR/s8_D${D}_M${M}_J${J}
[ -f $B.npz ] && exit 0
$PY $O/shape.py $SRC $B.in $M $J || exit 1
r=$($PY -u ladder_n.py solve $B.in $B.npz $D --exe=$O/bin/ladder_newton_e --threads=1 2>&1 | tail -1)
echo "D $D M $M J $J: $r" >> $DIR/grid.log
rm -f $B.in
