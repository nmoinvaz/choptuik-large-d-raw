#!/bin/bash
# asm_dh_run.sh NAME:RULES:BRANCH ...
cd $HOME/Source/i1122/asm
for s in "$@"; do IFS=: read n r b <<< "$s"; ./asm_dh.sh $n $r $b; done
echo "run-done $*" >> builds_dh.txt
