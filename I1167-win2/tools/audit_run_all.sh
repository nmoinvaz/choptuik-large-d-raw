#!/bin/bash
# run_all.sh: the audit's commands, the long ones first, 4 at a time
A=/c/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/t1167/audit
: > $A/out/_exits.txt
(grep -E "^(path_point|path_box|m1_c1|box_M1)\|" $A/cmds.txt; grep -vE "^(path_point|path_box|m1_c1|box_M1)\|" $A/cmds.txt) | tr '\n' '\0' | xargs -0 -P 4 -n 1 bash $A/run_one.sh
echo ALL_DONE >> $A/out/_exits.txt
