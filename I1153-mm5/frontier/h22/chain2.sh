#!/bin/bash
# t5's 03:03 order: R1 (D 3.0109375) and R2 (D 3.011) on 22 nodes, then the walk to D 3.010875 from F's converged state;
# t5's 03:40 order: R1 and R2 with --it_max 2 (Delta known to about 1e-12 after call 2; their states stay for a later floor run)
S=$HOME/Source/i1274-scratch; R=$HOME/Source/raw-1274; H=$R/I1153-mm5/frontier/h22
PY=$HOME/Source/venv-1274/bin/python; T="$PY -I $H/h22_tools.py"
SR1=$R/I1153-mm5/frontier/D3.0109375c/nh3109375cf_D3.010937_M320.npz
SR2=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/a0f44e64-c9ae-463e-88e9-a60b754810b9/scratchpad/r2/nh3110f_D3.0110_M320.npz
D21_R1=2.0793340200047192570406071399217768982717058229291
D21_R2=2.0803005936583870839454893927032852556608211009845
FJ=$H/F/nh31090625h22_D3.010906_M320.json; FN=${FJ%.json}.npz
log() { echo "$(date -u '+%H:%M:%S') $*" >> $H/probe_stop.txt; }
until grep -q "chain h22 rc" $H/chain.out 2>/dev/null; do sleep 15; done
$T conv $FJ || { log "STOP: F not converged, queue 2 not started"; exit 0; }
$T selftest >> $H/probe_stop.txt || { log "STOP: h22_tools selftest failed"; exit 0; }
run() {  # run NAME D TAGBASE SRC D21 : node_half, then the pilot to --it_max 2, then the report line; returns 1 on a stop
  NAME=$1; DD=$2; TAG=$3; SRC=$4; D21=$5; mkdir -p $H/$NAME
  log "$NAME: node_half on $(basename $SRC)"
  NICE=10 bash $S/nho.sh $H/run_${NAME}_nh.out $SRC $H/$NAME/start_D$DD.npz --side horizon --threads 8; rc=$?
  log "$NAME node_half exit $rc: $(grep -E '^(N1|N2|N3|block between|PASS|FAIL)' $H/run_${NAME}_nh.out | tr '\n' '|' | cut -c1-600)"
  [ $rc -eq 0 ] || { log "STOP: $NAME node_half failed, nothing else started"; return 1; }
  NICE=10 bash $S/pjo.sh $H/run_$NAME.out $H/$NAME/start_D$DD.npz $H/$NAME --tag $TAG --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 2
  JL=$(ls $H/$NAME/${TAG}_D*_M320.jsonl 2>/dev/null | head -n 1)
  [ -n "$JL" ] || { log "STOP: $NAME check: no jsonl"; return 1; }
  log "$($T rep2 $NAME $JL $D21 $H/$NAME/start_D$DD.json)"
  $T ok2 $JL || { log "STOP: $NAME check: fewer than 3 states or max|F| did not fall at each call, the queue stops here"; return 1; }
}
run R1 3.0109375 nh3109375h22 $SR1 $D21_R1 || exit 0
run R2 3.011 nh3110h22 $SR2 $D21_R2 || exit 0
J1=$(ls $H/R1/nh3109375h22_D*_M320.jsonl | head -n 1); J2=$(ls $H/R2/nh3110h22_D*_M320.jsonl | head -n 1)
D0=$($T lagr_json 3.010875 3.011 $J2 3.0109375 $J1 3.01090625 $FJ)
log "walk check: Delta0 $D0 (Lagrange through the 22-node Delta at 3.011, 3.0109375, 3.01090625)"
cat >> $H/README.md <<EOT

Walk Delta0 (written $(date -u '+%Y-%m-%d %H:%M') UTC, before the walk starts): $D0
From the 22-node Delta of R2 (3.011, after call 2) $($T lagr_json 3.011 3.011 $J2 3.011 $J2 3.011 $J2), R1 (3.0109375, after call 2) $($T lagr_json 3.0109375 3.0109375 $J1 3.0109375 $J1 3.0109375 $J1), F (3.01090625) $($PY -I -c "import json;print(json.load(open('$FJ'))['Delta_str'])"); Lagrange parabola in Decimal at 60 digits, \`h22_tools.py\` (its selftest, an exact quadratic, passes; its mutation fires).
EOT
mkdir -p $H/W
NICE=10 bash $S/pjo.sh $H/run_W.out $FN $H/W --D 3.010875 --Delta0 $D0 --tag nh3108750h22w --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8
WJ=$(ls $H/W/nh3108750h22w_D*_M320.json 2>/dev/null | head -n 1)
ok=$($PY -I $S/chk_rp.py "$WJ" "$D0" "${WJ%.json}.npz" 2>&1)
log "walk check: $ok"
log "queue 2 chain done"
