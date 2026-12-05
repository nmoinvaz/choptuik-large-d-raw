#!/bin/bash
# route_row.sh TAG: B11 item 6, route 2 of one row whose chain rwTAG_k13 exists: kf 15 from the kf 13 polish (rt15_TAG), kf 17 from that
# (rt17b_TAG), kf 21 from that (rt21b_TAG). A stage that fails B0 (conv and |F| <= 1e-50) stops it.
cd "$(dirname "$0")" || exit 1
tag=$1
ok() { python3 -c "import json,sys; r=json.loads(open('rec_$1.jsonl').readline()); sys.exit(0 if r['conv'] and r['F']<=1e-50 else 1)"; }
p=$(basename "$(ls states_kf/rw${tag}_k13/*.npz)" .npz)
bash run_kf.sh rt15_${tag} ../states_kf/rw${tag}_k13/$p.npz 15 > run_rt15_${tag}.log 2>&1
ok rt15_${tag} || { echo "rt15_${tag} failed B0"; exit 1; }
bash run_kf.sh rt17b_${tag} ../states_kf/rt15_${tag}/${p}_full.npz 17 > run_rt17b_${tag}.log 2>&1
ok rt17b_${tag} || { echo "rt17b_${tag} failed B0"; exit 1; }
bash run_kf.sh rt21b_${tag} ../states_kf/rt17b_${tag}/${p}_full_full.npz 21 > run_rt21b_${tag}.log 2>&1
ok rt21b_${tag} || echo "rt21b_${tag} failed B0"
