#!/bin/bash
# bars b and c of t5 m408 on W51r and W52r (stdout and exit codes); replan_delta_check.py is t5's, raw 4257a4116 I1153-mac/replan_h22/
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22; PY=$HOME/Source/venv-1274/bin/python
M=${RDC_DIR:-/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/a0f44e64-c9ae-463e-88e9-a60b754810b9/scratchpad/m404/I1153-mac/replan_h22}
RC=$HOME/Source/choptuik-1153q/hp/i1153/replan_check.py
j() { ls $1/nh*_M320.json | grep -v ckpt; }
N51=$(j $H/R4/W51r); N52=$(j $H/R4/W52r); S51=$(j $H/W51); S52=$(j $H/W52)
echo "new51 $N51"; echo "new52 $N52"
echo "=== b: replan_check.py W51r vs W51"; nice -n 10 $PY -I $RC $N51 $S51; echo "rc $?"
echo "=== b: replan_check.py W52r vs W52"; nice -n 10 $PY -I $RC $N52 $S52; echo "rc $?"
echo "=== c: replan_delta_check W51r, stored W51, neighbour W52"; nice -n 10 python3 -I $M/replan_delta_check.py $N51 $S51 $S52; echo "rc $?"
echo "=== c: replan_delta_check W52r, stored W52, neighbour W51"; nice -n 10 python3 -I $M/replan_delta_check.py $N52 $S52 $S51; echo "rc $?"
