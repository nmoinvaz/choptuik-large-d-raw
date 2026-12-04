#!/bin/bash
S=/c/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/i1081
mkdir -p $S/out; : > $S/out2/_exits.txt
# the long chains first (a ray run, then the checks), then the checks on stored rays
printf '%s\n' chain_9 chain_11 chain_13 r1_clean r1_nov exc1_clean exc1_nov exc1_old exc2_clean exc2_nov exc2_old m5_clean m5_nov | xargs -P 8 -n 1 bash $S/job.sh
echo ALL_DONE >> $S/out2/_exits.txt
