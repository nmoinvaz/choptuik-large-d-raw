#!/bin/bash
# run_one.sh LINE: "name|args": one command of the call-site audit (#1167), with DETLA_LA_COND_LOG on
export PYTHONUTF8=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
A=/c/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/t1167/audit
PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
name=${1%%|*}; args=${1#*|}
cd $A/work/solver/proof || exit 1
t0=$(date +%s)
DETLA_LA_COND_LOG=$(cygpath -m $A/out)/$name.tsv $PY $args > $A/out/$name.out 2>&1
echo "$name exit $? $(( $(date +%s)-t0 )) s" >> $A/out/_exits.txt
