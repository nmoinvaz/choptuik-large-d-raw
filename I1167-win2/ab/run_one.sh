#!/bin/bash
# run_one.sh VARIANT LINE: "name|args": one command of the A/B comparison (#1167) in work copy A (main) or B (the branch head)
export PYTHONUTF8=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
AB=/c/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/t1167/ab
PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
v=$1; line=$2
name=${line%%|*}; args=${line#*|}
mkdir -p $AB/out_$v
cd $AB/$v/solver/proof || exit 1
t0=$(date +%s)
$PY $args > $AB/out_$v/$name.out 2>&1
echo "$name exit $? $(( $(date +%s)-t0 )) s" >> $AB/out_$v/_exits.txt
