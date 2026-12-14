#!/bin/bash
# (e version: the pilot is main 4348563d's, which keeps junk_edge_sigma in its logged steps; the window rule is window_log.py of t5's hc of 14 Dec 2026 (edge[w-1] as the window top, agreement over the values below 1e-2 of it). The c version, kept as run_h22_s3c_walk_orig.sh, is a shim that runs this one.)
# #1153 h22 step (iii) (t5's hc 02:47 UTC 14 Dec 2026): the M 384 walk on from the 22-node state of D 3.0150 (stage 2), the list and the recipe of
# run_walk384j_ext.sh: 3.0145 3.0140 3.0135 3.0130 3.0125 3.0120 3.0115 3.01125 3.0110. The build wants four states in one node layout, so the
# converged 21-node states of 3.0155, 3.0160 and 3.0170 are given the node at x 0.9875 by node_half.py (not solved again). Per point: the two build
# controls (each exits 1), the build, blockF, the pilot (--junk 8 --it_max 6 --start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, alone,
# 36000 s cap), walk_check3.py against the M 320 row of the 21-node table (bar 5e-6), and where m320_22node_rows.csv has a row of D, against that 22-node row too (t5, hc 02:52
# UTC 14 Dec: a trip of the 21-node row ends the walk only when the 22-node row trips as well or there is none), a push. A miss ends the walk; a rerun skips finished work.
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
S=$LIVE/I1153-dh610/nh
H=$S/h22
O=$S/cont384j
PY=$HOME/Source/venv-1153/bin/python3
PILOT=i1153/pilot_4348563d.py   # main 4348563d's pilot.py (blob 6dca4730, sha256 982c62f1...), with its nleq.py (c1e300ad) beside it in the worktree
EDGE=${EDGE:-8}
WF=$H/window_next.txt             # the window of the next point: window_log.py --next after each point (t5's rule)
CAP=36000
TABLE=$O/delta_tilted_lowD_b4118a19.csv
BAR=5e-6
DS=(${PTS:-3.0145 3.0140 3.0135 3.0130 3.0125 3.0120 3.0115 3.01125 3.0110})  # PTS: a shorter list (the first point only, then stage 1)
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
if [ -n "${DRY:-}" ]; then log() { echo "LOG $*"; }; fi
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
Z1=($H/D3.0150/cj30150h22_D3.0150_M384.npz)
[ -f "${Z1[0]}" ] || [ -z "${Z1FAIL:-}" ] || Z1=(${Z1[0]%.npz}_fail.npz)   # Z1FAIL=1: the 22-node state at its floor, when t5 accepts it
[ -n "${DRY:-}" ] || [ -f "${Z1[0]}" ] || { log "stage 3: no 22-node state of 3.0150"; exit 3; }
ZS=(${Z1[0]})
mkdir -p $H/conv $H/logs
for d in 3.0155 3.0160 3.0170; do
  OUT=$H/conv/cj${d//./}h22c_D${d}_M384.npz
  if [ -z "${DRY:-}" ] && [ ! -f $OUT ]; then
    IN=($O/D$d/cj${d//./}_D*_M384.npz)
    [ -f "${IN[0]}" ] || { log "stage 3: no converged state of D $d"; exit 3; }
    PYTHONPATH=$HOME/Source/scratch1153/overlay nice -n 10 $PY -u i1153/node_half.py ${IN[0]} $OUT --side horizon --threads 10 > $H/conv/node_half_$d.out 2>&1
    rc=$?; log "stage 3 node_half of D $d rc $rc"
    [ $rc = 0 ] || { log "stage 3 FAIL: node_half of D $d failed"; exit 6; }
  fi
  ZS+=($OUT)
done
log "stage 3 start: Z1 ${ZS[0]##*/}, Z2-Z4 the node_half'd 3.0155, 3.0160, 3.0170, table $(basename $TABLE), bar $BAR, worktree rev $(git rev-parse --short=8 HEAD), pilot $PILOT sha256 $(sha256sum $PILOT | cut -c1-8), window_log.py sha256 $(sha256sum $H/window_log.py | cut -c1-8)"
for D in "${DS[@]}"; do
  P=$H/D$D
  t=h${D//./}
  W=$(cat $WF 2>/dev/null || echo 24)
  if [ -n "${DRY:-}" ]; then echo "plan D $D tag $t Z1-Z4 $(for z in "${ZS[@]:0:4}"; do basename $z; done | tr '\n' ' ')"; ZS=($P/cj${D//./}h22_D${D}_M384.npz "${ZS[@]}"); continue; fi
  mkdir -p $P
  [ -e $P/README.md ] || cat > $P/README.md <<EOF
# I1153-dh610/nh/h22/D$D: the M 384 walk with --junk $W --junk_edge $EDGE and 22 nodes at D $D

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 02:47 UTC, 14 Dec 2026).
The nodes are those of the 21-node walk and one at x 0.9875 (node_half.py --side horizon, main 9781a75f4). The M 320 row of the check is the 21-node row.
Start built by march_rn.py --build (controls sign and zero first, each exits 1) from $(for z in "${ZS[@]:0:4}"; do basename $z; done | tr '\n' ' '),
then pilot_4348563d.py (main 4348563d) --junk $W --junk_edge $EDGE --it_max 6 --start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, alone, worktree choptuik-1153-nh.
Script run_h22_s3_walk.sh, forecasts and scoring desk_h22.md, check walk_check3.py (delta_tilted_lowD_b4118a19.csv, bar $BAR, and m320_22node_rows.csv when it has a row of D).
EOF
  RJ=($P/cj${D//./}h22_D*_M384.json)
  if [ ! -e "${RJ[0]}" ]; then
    START=($P/${t}qs_D*_M384.npz)
    if [ ! -e "${START[0]}" ]; then
      for mu in sign zero; do
        nice -n 10 $PY -u i1153/march_rn.py --build $P ${ZS[0]} ${ZS[1]} ${ZS[2]} $D --tag ${t}_$mu --threads 10 --mutate $mu \
          --delta0 quad --hold_k 60 --z4 ${ZS[3]} --refs $LIVE-push > $P/${t}_${mu}_build.out 2>&1
        rc=$?; log "D $D control $mu rc $rc (must be 1)"
        [ $rc = 1 ] || { log "point $D MISS: control $mu did not fail: the walk ends"; exit 5; }
      done
      nice -n 10 $PY -u i1153/march_rn.py --build $P ${ZS[0]} ${ZS[1]} ${ZS[2]} $D --tag ${t}q --threads 10 --delta0 quad \
        --hold_k 60 --z4 ${ZS[3]} --refs $LIVE-push > $P/${t}q_build.out 2>&1
      rc=$?; log "D $D build rc $rc"
      [ $rc = 0 ] || { log "point $D MISS: the build failed: the walk ends"; exit 6; }
      START=($P/${t}qs_D*_M384.npz)
    fi
    [ -e "${START[0]}" ] || { log "point $D MISS: no start state: the walk ends"; exit 6; }
    nice -n 10 $PY -u $S/cont384/blockF.py ${START[0]} --threads 10 --out $P/blockF_$D.md > $H/logs/blockF_$D.out 2>&1
    log "D $D blockF rc $?"
    log "D $D pilot start, junk $W, junk_edge $EDGE, timeout $CAP s"
    PYTHONPATH=$HOME/Source/scratch1153/overlay timeout $CAP nice -n 10 $PY -u $PILOT ${START[0]} $P --tag cj${D//./}h22 \
      --threads 10 --start_max 1e-2 --tol 1e-12 --floor_cut 10 --junk $W --junk_edge $EDGE --it_max 6 >> $H/logs/$D.out 2>&1
    log "D $D pilot end rc $?"
    RJ=($P/cj${D//./}h22_D*_M384.json)
  fi
  [ -e "${RJ[0]}" ] || { log "point $D MISS: no result json: the walk ends"; exit 7; }
  $PY -I $H/walk_check3.py ${RJ[0]} $D $TABLE $BAR $H/m320_22node_rows.csv >> $H/run.out 2>&1 || { log "point $D MISS: the check failed: the walk ends"; exit 7; }
  NPZ=($P/cj${D//./}h22_D*_M384.npz)
  [ -e "${NPZ[0]}" ] || { log "point $D MISS: no converged state: the walk ends"; exit 7; }
  log "point $D PASS, state ${NPZ[0]##*/}"
  $PY -I $H/window_log.py --out $H/junk_window_h22.csv $H/D*/cj*h22_D*_M384.jsonl >> $H/run.out 2>&1
  NW=$($PY -I $H/window_log.py --next $P/cj${D//./}h22_D*_M384.jsonl 2>> $H/run.out); wrc=$?
  log "D $D window $W, next window $NW (window_log.py --next rc $wrc)"
  if [ $wrc != 0 ]; then
    bash $HOME/Source/scratch1153/pushraw.sh I1153-dh610/nh/h22 "I1153-dh610: h22 D $D, M 384 22-node walk point" >> $H/run.out 2>&1
    log "point $D: window rule ended the walk ($NW): report"; exit 9
  fi
  echo $NW > $WF
  ZS=(${NPZ[0]} "${ZS[@]}")
  bash $HOME/Source/scratch1153/pushraw.sh I1153-dh610/nh/h22 "I1153-dh610: h22 D $D, M 384 22-node walk point" >> $H/run.out 2>&1 \
    || log "push after $D failed (the walk goes on)"
done
log "stage 3 end: all nine points passed"
