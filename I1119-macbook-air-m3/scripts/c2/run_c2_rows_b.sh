#!/bin/bash
# #1119 step 4, cut 2 on macbook-air-m3, trimmed memory rows (t5): the list air_c2_b1.txt, one at a time. Removes its own launchd job at the end.
R=$HOME/Source/i1119
bash $R/c2/profair_c2.sh $R/c2/air_c2_b1.txt
launchctl remove com.i1119.c2_rows_b
