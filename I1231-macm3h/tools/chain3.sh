#!/bin/bash
# chain3.sh: after the item 4 resume: D 3.1 M 512 two-pass (stopped at its pass 2 row), then D 3.35 M 320 with node 0.95; 8 h limits
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3h
cd $O
while pgrep -f "highm_check.py lift --M=512" > /dev/null || pgrep -f "tools/r_point.sh" > /dev/null; do sleep 30; done
bash tools/n_point.sh D3.1_M512_pass2 512 $O/inputs/lift1231m_D3.1000_M512.npz lift1231q 14400 --it_max=3 &
while true; do
  sleep 20
  pgrep -f "highm_check.py lift --M=512" > /dev/null || break
  if [ -f out/lift_D3.1_M512_pass2_points.jsonl ] && grep -q "pass 2 (re-planned)" out/lift_D3.1_M512_pass2_points.jsonl; then
    sleep 5; pkill -f "highm_check.py lift --M=512"
  fi
done
wait
bash tools/n_point.sh D3.35_M320_n95 320 $O/inputs/lift1231_D3.3500_M256.npz lift1231r 14400 --kc=100 --ks=600 --nodes=0.0025,0.005,0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.95 --renode_h=0.001
echo chain3 done >> logs/points.exit
