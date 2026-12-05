#!/usr/bin/env bash
# #1153 (t5, 5 Dec): the D 3.03875 M 320 solve was launched with --tol 1e-28 before the feeder rule (stop at |F| < 1e-12) was
# agreed. When a state with |F| < 1e-12 is checkpointed (the log's last line is the next "Newton call", written after the
# checkpoint), stop the solve's unit and resume it from the checkpoint with --tol 1e-12, which ends on reason tol with no call.
# systemd-run --user --unit=i1153trim bash <this file>
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
HP=$HOME/Source/choptuik-1153/hp
B=p5x_D3.038750_M320; U=i1153p5x-d303875-m320
cd $RAW
until [ -s $U.rc ] || { tail -n 1 $B.log | grep -q 'Newton call' && tail -n 1 $B.jsonl | jq -e '.F < 1e-12' > /dev/null; }; do sleep 5; done
[ -s $U.rc ] && { echo "unit ended by itself, rc $(cat $U.rc)"; exit 0; }
echo "$(date -u '+%H:%M:%S') trigger: $(tail -n 1 $B.log)"
systemctl --user stop $U
while systemctl --user is-active --quiet $U; do sleep 1; done
[ -e $U.rc ] && echo "rc after stop: $(cat $U.rc)"
Z1=$RAW/p5sr_D3.0400_M320.npz; Z2=$RAW/replan_D3.0425_M320.npz
systemd-run --user --unit=$U -p RuntimeMaxSec=36000 bash -lc \
  "cd $HP && source ~/Source/venv-1153/bin/activate && nice -n 10 python3 i1153/pilot.py $Z1 $RAW --D 3.03875 --Delta0 2.394606364571 --prev $Z2 --it_max 12 --tag p5x --threads 10 --start_max 0.1 --tol 1e-12 --min_cut 2 --gate_calls 3 --gate_F 1e-3 >> $RAW/$U.out 2>&1; echo \$? > $RAW/$U.rc"
echo "$(date -u '+%H:%M:%S') resumed with --tol 1e-12"
