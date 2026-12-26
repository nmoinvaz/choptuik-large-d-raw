#!/bin/bash
# chain.sh DIR D J SRC M...: gridjob.sh at each M in turn, each from the state just solved
DIR=$1; D=$2; J=$3; SRC=$4; shift 4
for M in "$@"; do
  /home/nathan/Source/out-1326s8/gridjob.sh $DIR $D $M $J $SRC || exit 1
  SRC=$(realpath $DIR)/s8_D${D}_M${M}_J${J}.txt; [ -f $SRC ] || exit 1
done
