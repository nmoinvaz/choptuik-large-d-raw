#!/bin/bash
# cen.sh BIN NAME START OUT J ARGS: one double-double solve with the weak directions from the center series (--centre=J), all at once
b=$1 n=$2 s=$3 o=$4 j=$5; shift 5
~/Source/out-1328d/cut.sh $b $n $s $o --prec=d --iter=12 --centre=$j "$@"
