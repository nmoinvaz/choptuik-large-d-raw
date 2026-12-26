#!/bin/bash
S=/Users/nathan/Source/out-1326s4low/states
cd /Users/nathan/Source/out-1326s4rt || exit 1
for t in 0.97 0.98 0.985 0.99 0.995; do ./floor_table.sh 9 $S/s4_D9_M57_J2000.txt $t 256; ./floor_table.sh 8.5 $S/s4_D8.5_M49_J2600.txt $t 256; echo "top $t done $(date -u +%H:%M)"; done
for g in 128 192; do ./floor_table.sh 9 $S/s4_D9_M57_J2000.txt 0.99 $g; ./floor_table.sh 8.5 $S/s4_D8.5_M49_J2600.txt 0.99 $g; echo "grid $g done $(date -u +%H:%M)"; done
