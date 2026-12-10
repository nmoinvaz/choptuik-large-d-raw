#!/bin/bash
# chain.sh: waits for the D 3.175 run, then D 3.35 M 320 (full lift), then the two pass-2 runs (stopped at their pass 2 row)
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3h
cd $O
while pgrep -f "highm_check.py lift --M=384" > /dev/null; do sleep 20; done
bash tools/n_point.sh D3.35_M320 320 $O/inputs/lift1231_D3.3500_M256.npz lift1231o 3500
for spec in "D3.06875_M512_pass2 lift1231p lift1231h_D3.068750_M512.npz 12000" "D3.1_M512_pass2 lift1231q lift1231m_D3.1000_M512.npz 9600"; do
  set -- $spec
  bash tools/n_point.sh $1 512 $O/inputs/$3 $2 $4 --it_max=3 &
  while pgrep -f "highm_check.py lift --M=512" > /dev/null; do
    if [ -f out/lift_$1_points.jsonl ] && grep -q "pass 2 (re-planned)" out/lift_$1_points.jsonl; then
      sleep 5; pkill -f "highm_check.py lift --M=512"
    fi
    sleep 20
  done
  wait
done
echo chain done >> logs/points.exit
