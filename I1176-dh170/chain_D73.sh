#!/bin/bash
# chain_D73.sh: kf 21 from the kf 17 polish at D 73 (B8b), then no cut from the kf 21 polish; a stage that fails B0 stops the chain.
cd "$(dirname "$0")" || exit 1
ok() { python3 -c "import json,sys; r=json.loads(open('rec_$1.jsonl').readline()); sys.exit(0 if r['conv'] and r['F']<=1e-50 else 1)"; }
bash run_kf.sh kf21_D73c pin5_D73.0000_K17.npz 21 > run_kf21_D73c.log 2>&1
if ok kf21_D73c; then
  cp states_kf/kf21_D73c/pin5_D73.0000_K17_full.npz inputs/pin5_D73.0000_K21.npz
  bash run_kf.sh kfn_D73c pin5_D73.0000_K21.npz -1 > run_kfn_D73c.log 2>&1
else
  echo "kf21_D73c failed B0: kf 19 stage next (B8b item 3)"
fi
