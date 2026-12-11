#!/bin/bash
cd /home/sprite/wac22/solver/harmony/brownian
source /home/sprite/venv/bin/activate
while pgrep -f "sweep_D.py 300 .*sweep300/sweep_D_[ABCD].jsonl" > /dev/null; do sleep 5; done
run() { nice -n 10 timeout 1190 python sweep_D.py 300 $2 /home/sprite/outac22/sweep300/sweep_D_$1.jsonl 0 1.0 0 40 > /home/sprite/outac22/sweep300/run_$1.log 2>&1 & }
run E 24,13
run F 18,15
run G 9.5,6.5
run H 8.5,5.5
wait
