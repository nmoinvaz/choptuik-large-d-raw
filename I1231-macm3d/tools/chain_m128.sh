#!/bin/bash
# chain_m128.sh: D 4.25, 5.5, 5.75 in turn; each point under run_point.py's stop rules
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3d
$O/tools/m128_point.sh 4.25 300 1000 4 > $O/logs/chain_m128_4.25.out 2>&1
$O/tools/m128_point.sh 5.5 400 1600 4 > $O/logs/chain_m128_5.5.out 2>&1
$O/tools/m128_point.sh 5.75 400 1200 4 > $O/logs/chain_m128_5.75.out 2>&1
