#!/bin/bash
S=/c/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/fitaudit
cd $S && PYTHONUTF8=1 python fa_pool.py $1.tsv $S/out --procs ${2:-5} >> $S/pool_$1.log 2>&1
echo "POOL $1 DONE" >> $S/pool_$1.log
