#!/bin/bash
# extras.sh WHICH: the controls at D 40 (stem up7_D40.0201), after chain.sh D40 has its polishes.
#   route: kf 15 from the kf 13 polish, kf 17 from that, kf 21 from that (rt15_D40, rt17b_D40, rt21b_D40); the kf 21 Delta must equal k21_D40's
#   p13:   kf 13 re-polish of the kf 13 polish (r3_13_D40), then the plants 1e-15, 1e-18, 1e-21 on it (pl13_<S>_D40)
#   p21:   the same at kf 21 on the kf 21 polish (r3_21_D40, pl21_<S>_D40)
cd "$(dirname "$0")" || exit 1
w=$1; stem=up7_D40.0201
ok() { python3 -c "import json,sys; r=json.loads(open('rec_$1.jsonl').readline()); sys.exit(0 if r['conv'] and r['F']<=1e-50 else 1)"; }
slot() { while [ "$(pgrep -u "$USER" -x python -c)" -ge 4 ]; do sleep 5; done; }
case $w in
  route)
    while [ ! -f ok_k13_D40 ]; do sleep 10; done
    slot; bash run_kf.sh rt15_D40 ../states_kf/k13_D40/${stem}_full.npz 15 > run_rt15_D40.log 2>&1
    ok rt15_D40 || { echo "rt15_D40 failed B0"; exit 1; }
    slot; bash run_kf.sh rt17b_D40 ../states_kf/rt15_D40/${stem}_full_full.npz 17 > run_rt17b_D40.log 2>&1
    ok rt17b_D40 || { echo "rt17b_D40 failed B0"; exit 1; }
    slot; bash run_kf.sh rt21b_D40 ../states_kf/rt17b_D40/${stem}_full_full_full.npz 21 > run_rt21b_D40.log 2>&1
    ok rt21b_D40 || echo "rt21b_D40 failed B0" ;;
  p13|p21)
    k=${w#p}; flag=ok_k13_D40; p=../states_kf/k13_D40/${stem}_full.npz
    [ $k = 21 ] && { flag=ok_k21_D40; p=../states_kf/k21_D40/${stem}_full_full_full.npz; }
    while [ ! -f $flag ]; do sleep 10; done
    slot; bash run_kf.sh r3_${k}_D40 $p $k > run_r3_${k}_D40.log 2>&1
    for s in 1e-15 1e-18 1e-21; do slot; bash run_kf.sh pl${k}_${s}_D40 $p $k $s > run_pl${k}_${s}_D40.log 2>&1; done ;;
esac
