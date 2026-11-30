#!/bin/bash
# stress_dh_run.sh TIMEOUT NAME:RULES ...
R=$HOME/Source/i1122
cd $R/asm
TO=$1; shift
for P in "$@"; do ./stress_dh.sh ${P%%:*} ${P##*:} $TO; done
echo "run-done $*" >> stress_dh.txt
