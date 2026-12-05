#!/bin/bash
# step 1: the mapped D 3.05 states at L 0.4, from the uniform M 384 state: M' 160, then 128 from it, then 96 from that
# (#1072 step 3b/3c order). s0 is what resolve_s0 picks for L 0.4 on the M 384 state (1.9634954084936205). A solve that
# does not converge ends the chain (stop rule S1).
O=$1
cd ~/Source/choptuik-i1203/hp
P=~/venv-i1157/bin/python
U=data/lowD_states/lowDhm_x0.000157-0.975_D3.0500_M384.npz
S0=1.9634954084936205
B=lowDhm_x0.000157-0.975_D3.0500_M384
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
src=$U
for Mp in 160 128 96; do
  t=$(date +%s)
  nice -n 10 $P -u tau_map_gain.py solve $src --pairs 0.4:$Mp --s0 $S0 --states $O/states --out $O/step1/solve.jsonl --threads 6
  rc=$?
  echo "solve M' $Mp rc $rc $(( $(date +%s) - t )) s $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
  [ $rc -ne 0 ] && { echo "job rc $rc (S1)"; exit $rc; }
  B=tmap_${B}_L0.4_M${Mp}_s1.9635
  src=$O/states/$B.npz
  [ -f $src ] || { echo "job rc 9: $src not saved"; exit 9; }
done
echo "job rc 0 $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
