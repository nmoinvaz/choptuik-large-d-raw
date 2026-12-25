#!/bin/bash
# two.sh BIN NAME START ARGS: a solve without the weak directions, in double-double to cut 1e-14, then in quad-double to the
# last of $L, where nothing should be left out
cd ~/Source/out-1328d; b=$1 n=$2 s=$3; shift 3
./cut.sh $b ${n}_dd $s st/${n}_dd.rts --prec=d --weak=${W:-110} --iter=12 --cut=${S:-1e-2,1e-3,1e-4,1e-5,1e-6,1e-7,1e-8,1e-9,1e-10,1e-11,1e-12,1e-13,1e-14} "$@" &&
./cut.sh $b ${n}_qd st/${n}_dd.rts st/${n}_qd.rts --prec=q --weak=${V:-48} --iter=8 --cut=${L:-1e-15,1e-17,1e-19,1e-21,1e-23,1e-25,1e-27,1e-29,1e-31,1e-33,1e-35,1e-37,1e-39,1e-41} --keep=st/${n}_stage.rts --dirs=log/dirs_$n.csv
