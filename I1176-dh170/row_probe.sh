#!/bin/bash
# row_probe.sh TAG FILE: B11 item 7, one row whose kf 13 stage stalls. kf 17 straight from the stored state inputs/rows/FILE, kf 21 from that polish; a
# stage that fails B0 (conv and |F| <= 1e-50) stops it. Records rec_rw<TAG>_k17, _k21; logs run_rw<TAG>_k17.log, _k21.log.
cd "$(dirname "$0")" || exit 1
tag=$1; f=$2; stem=${f%.npz}
ok() { python3 -c "import json,sys; r=json.loads(open('rec_$1.jsonl').readline()); sys.exit(0 if r['conv'] and r['F']<=1e-50 else 1)"; }
bash run_kf.sh rw${tag}_k17 rows/$f 17 > run_rw${tag}_k17.log 2>&1
ok rw${tag}_k17 || { echo "rw${tag}_k17 failed B0"; exit 1; }
bash run_kf.sh rw${tag}_k21 ../states_kf/rw${tag}_k17/${stem}_full.npz 21 > run_rw${tag}_k21.log 2>&1
ok rw${tag}_k21 || echo "rw${tag}_k21 failed B0"
