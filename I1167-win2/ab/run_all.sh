#!/bin/bash
# run_all.sh: the commands of cmds.txt in work copy A and in work copy B, 4 at a time in each, the long ones first
AB=/c/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/t1167/ab
LONG='^(vi_krawczyk|path_point|path_box|m1_c1|box_M1|b8m_lc)\|'
for v in A B; do
  mkdir -p $AB/out_$v; : > $AB/out_$v/_exits.txt
  ( (grep -E "$LONG" $AB/cmds.txt; grep -vE "$LONG" $AB/cmds.txt) | tr '\n' '\0' | xargs -0 -P 4 -I{} bash $AB/run_one.sh $v {}; echo ALL_DONE >> $AB/out_$v/_exits.txt ) &
done
wait
