#!/bin/bash
# cov.sh TAG RP R0 DISCS : H2 covering at one zero (centre_TAG.txt), run directory $OUT/cov/TAG
source /home/nathan/Source/out-360z/env.sh
TAG=$1; RP=$2; R0=$3; DISCS=$4
P=$(cat $OUT/centre_$TAG.txt)
D=$OUT/cov/$TAG; mkdir -p $D
C="$PY lemma6b1_cover_M3_rp.py --rp=$RP --r0=$R0 --discs=$DISCS"
A="--M=3 --x=$P --h=1e-11 --tag=_$TAG --runsdir=$D"
set -x
$C design $A > $D/design.txt
$C ray --c1 $A || exit 1
$C rows $A || exit 1
$C check $A --json=$D/check.json || exit 1
$C c1check $A || exit 1
$C mutate --j=11 $A
