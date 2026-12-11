#!/bin/bash
# waits for wave 1 (sweep_D.py 210 ... sweep210/sweep_D_[A-D]) to end, then runs wave 2 on the new D values
cd /home/sprite/wac22/solver/harmony/brownian
source /home/sprite/venv/bin/activate
while pgrep -f "sweep_D.py 210 .*sweep_D_[ABCD].jsonl" > /dev/null; do sleep 5; done
run() { nice -n 10 timeout 1190 python sweep_D.py 210 $2 /home/sprite/outac22/sweep210/sweep_D_$1.jsonl > /home/sprite/outac22/sweep210/run_$1.log 2>&1 & }
run E 200,125,90,72
run F 56,45,36,28
run G 22,18,15,13
run H 11,9,150,300
wait
