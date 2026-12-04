#!/bin/bash
# route_D73.sh: B9 item 1, the D 73 pilot: kf 17 from the kf 15 polish (rt17b_D73), then kf 21 from that polish (rt21b_D73). When the
# kf 17 stage fails B0, the fallback written in B9: kf 17 from the stored state S (rt17s_D73), then kf 21 (rt21s_D73). A stage that fails B0
# stops the chain.
cd "$(dirname "$0")" || exit 1
ok() { python3 -c "import json,sys; r=json.loads(open('rec_$1.jsonl').readline()); sys.exit(0 if r['conv'] and r['F']<=1e-50 else 1)"; }
bash run_kf.sh rt17b_D73 pin5_D73.0000_K15.npz 17 > run_rt17b_D73.log 2>&1
if ok rt17b_D73; then
  cp states_kf/rt17b_D73/pin5_D73.0000_K15_full.npz inputs/pin5_D73.0000_K17b.npz
  bash run_kf.sh rt21b_D73 pin5_D73.0000_K17b.npz 21 > run_rt21b_D73.log 2>&1
else
  echo "rt17b_D73 failed B0: fallback rt17s_D73 from S (B9 item 1)"
  bash run_kf.sh rt17s_D73 pin5_D73.0000.npz 17 > run_rt17s_D73.log 2>&1
  if ok rt17s_D73; then
    cp states_kf/rt17s_D73/pin5_D73.0000_full.npz inputs/pin5_D73.0000_K17s.npz
    bash run_kf.sh rt21s_D73 pin5_D73.0000_K17s.npz 21 > run_rt21s_D73.log 2>&1
  else
    echo "rt17s_D73 failed B0: stop rule (a) of B9"
  fi
fi
