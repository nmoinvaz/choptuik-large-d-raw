#!/bin/bash
S=/Users/nathan/Source/out-1326s4low/states
cd /Users/nathan/Source/out-1326s4rt || exit 1
for g in 320 384; do ./floor_table.sh 8.5 $S/s4_D8.5_M49_J2600.txt 0.99 $g; ./floor_table.sh 9 $S/s4_D9_M57_J2000.txt 0.99 $g; echo "grid $g done $(date -u +%H:%M)"; done
