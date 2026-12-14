#!/bin/bash
# #1153 cont384j extension (t5's hc 00:35 UTC 14 Dec 2026): after run_walk384j.sh ends with all five points passed, the same recipe
# below D 3.015 at steps of 0.0005 to 3.0115, then 0.00025: 3.0145 3.0140 3.0135 3.0130 3.0125 3.0120 3.0115 3.01125 3.0110. Per point: the
# two build controls (each must exit 1), the build (cubic through the four nearest converged M 384 states above it, k >= 60 of a_h and m_h
# held at Z1), blockF, the pilot (--junk 8 --it_max 6 --start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, alone, 36000 s cap),
# walk_check2.py (converged, |F| < 1e-12, Delta within BAR of the M 320 row of the table), a push. A miss ends the walk. A rerun skips
# what a point already has. The floor calls (run_floor384j_all.sh) follow when this walk ends or stops.
# systemd-run --user --unit=i1153walkj2 bash run_walk384j_ext.sh      DRY=1 bash run_walk384j_ext.sh prints the plan and runs nothing
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
S=$LIVE/I1153-dh610/nh
O=$S/cont384j
PY=$HOME/Source/venv-1153/bin/python3
CAP=36000
TABLE=$O/delta_tilted_lowD_b4118a19.csv
BAR=5e-6
DS=(3.0145 3.0140 3.0135 3.0130 3.0125 3.0120 3.0115 3.01125 3.0110)
if [ -n "${DRY:-}" ]; then log() { echo "LOG $*"; }; else log() { echo "$(date -u '+%F %T') UTC $*" >> $O/run.out; }; fi
if [ -z "${DRY:-}" ]; then
  until ! systemctl --user is-active -q i1153walkj; do sleep 60; done
  grep -q "walk end: all five points passed" $O/run.out || { log "the first walk did not end with all five points passed: no extension"; exit 4; }
  for u in i1153junk3 i1153ab320v1274 i1153ab320v1153 i1153nh16t10 i1153nh16 i1153polish; do
    systemctl --user is-active -q $u && { log "unit $u active: not starting the extension"; exit 3; }
  done
  cd $HOME/Source/choptuik-1153-nh/hp || exit 1
fi
REV=$(git -C $HOME/Source/choptuik-1153-nh/hp rev-parse --short=8 HEAD)
ZS=()
for d in 3.0150 3.0155 3.0160 3.0170; do
  f=($O/D$d/cj${d//./}_D*_M384.npz)
  [ -n "${DRY:-}" ] || [ -e "${f[0]}" ] || { log "missing the converged state of D $d"; exit 3; }
  ZS+=(${f[0]})
done
mkdir -p $O/logs
OUT=$O/run.out; [ -n "${DRY:-}" ] && OUT=/dev/null
$PY -I $O/walk_check2.py --selftest >> $OUT 2>&1 || { log "walk_check2 selftest failed: stop"; exit 4; }
log "extension start, rev $REV, venv-1153 with the overlay for the pilots, table $(basename $TABLE), bar $BAR"
for D in "${DS[@]}"; do
  P=$O/D$D
  t=c${D//./}
  echo "plan D $D tag ${t} folder $P Z1 $(basename ${ZS[0]}) Z2 $(basename ${ZS[1]}) Z3 $(basename ${ZS[2]}) Z4 $(basename ${ZS[3]})" | { [ -n "${DRY:-}" ] && cat || cat > /dev/null; }
  if [ -n "${DRY:-}" ]; then ZS=($P/cj${D//./}_planned.npz "${ZS[@]}"); continue; fi
  mkdir -p $P
  [ -e $P/README.md ] || cat > $P/README.md <<EOF
# I1153-dh610/nh/cont384j/D$D: the M 384 walk with --junk 8 at D $D

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 00:35 UTC, 14 Dec 2026).
Start built by march_rn.py --build (controls sign and zero first, each exits 1) from $(for z in "${ZS[@]}"; do basename $z; done | tr '\n' ' '),
then pilot.py --junk 8 --it_max 6 --start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, alone, worktree choptuik-1153-nh at $REV.
Script run_walk384j_ext.sh, forecasts and scoring desk_cont384j.md, check walk_check2.py (M 320 row of delta_tilted_lowD_b4118a19.csv, bar $BAR).
EOF
  RJ=($P/cj${D//./}_D*_M384.json)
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
    nice -n 10 $PY -u $S/cont384/blockF.py ${START[0]} --threads 10 --out $P/blockF_$D.md > $O/logs/blockF_$D.out 2>&1
    log "D $D blockF rc $?"
    log "D $D pilot start, timeout $CAP s"
    PYTHONPATH=$HOME/Source/scratch1153/overlay timeout $CAP nice -n 10 $PY -u i1153/pilot.py ${START[0]} $P --tag cj${D//./} \
      --threads 10 --start_max 1e-2 --tol 1e-12 --floor_cut 10 --junk 8 --it_max 6 >> $O/logs/$D.out 2>&1
    log "D $D pilot end rc $?"
    RJ=($P/cj${D//./}_D*_M384.json)
  fi
  [ -e "${RJ[0]}" ] || { log "point $D MISS: no result json: the walk ends"; exit 7; }
  $PY -I $O/walk_check2.py ${RJ[0]} $D $TABLE $BAR >> $O/run.out 2>&1 || { log "point $D MISS: the check failed: the walk ends"; exit 7; }
  NPZ=($P/cj${D//./}_D*_M384.npz)
  [ -e "${NPZ[0]}" ] || { log "point $D MISS: no converged state: the walk ends"; exit 7; }
  log "point $D PASS, state ${NPZ[0]##*/}"
  ZS=(${NPZ[0]} "${ZS[@]}")
  bash $HOME/Source/scratch1153/pushraw.sh I1153-dh610/nh/cont384j "I1153-dh610: cont384j D $D, M 384 --junk walk point" >> $O/run.out 2>&1 \
    || log "push after $D failed (the walk goes on)"
done
log "extension end: all nine points passed"
