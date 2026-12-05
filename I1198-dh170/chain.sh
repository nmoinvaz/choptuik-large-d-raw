#!/bin/bash
# chain.sh NODE FILE: the 13 -> 17 -> 21 -> no-cut chain of one node from the stored state inputs/FILE. Each stage starts from the
# previous stage's polish; a stage that fails B0 (conv and |F| <= 1e-50) stops the chain. Records rec_k13_NODE, rec_k17_NODE,
# rec_k21_NODE, rec_kn_NODE; flags ok_k13_NODE, ok_k21_NODE for extras.sh.
cd "$(dirname "$0")" || exit 1
node=$1; f=$2; stem=${f%.npz}
ok() { python3 -c "import json,sys; r=json.loads(open('rec_$1.jsonl').readline()); sys.exit(0 if r['conv'] and r['F']<=1e-50 else 1)"; }
bash run_kf.sh k13_$node $f 13 > run_k13_$node.log 2>&1
ok k13_$node || { echo "k13_$node failed B0"; exit 1; }
touch ok_k13_$node
bash run_kf.sh k17_$node ../states_kf/k13_$node/${stem}_full.npz 17 > run_k17_$node.log 2>&1
ok k17_$node || { echo "k17_$node failed B0"; exit 1; }
bash run_kf.sh k21_$node ../states_kf/k17_$node/${stem}_full_full.npz 21 > run_k21_$node.log 2>&1
ok k21_$node || { echo "k21_$node failed B0"; exit 1; }
touch ok_k21_$node
bash run_kf.sh kn_$node ../states_kf/k21_$node/${stem}_full_full_full.npz -1 > run_kn_$node.log 2>&1
ok kn_$node || { echo "kn_$node failed B0"; exit 1; }
touch ok_kn_$node
