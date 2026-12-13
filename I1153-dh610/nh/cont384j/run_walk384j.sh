#!/bin/bash
# #1153 cont384j (t5's hc 16:12 UTC 13 Dec 2026): the M 384 walk with --junk 8 from the converged B (D 3.0184) and A (D 3.0193) down to
# the D of the M 320 table: 3.0180, 3.0170, 3.0160, 3.0155, 3.0150, in that order. Per point: the two build controls (each must exit 1), the
# build (cubic through the four nearest converged M 384 states above it, k >= 60 of a_h and m_h held at Z1, as the cont384 starts),
# blockF, the pilot of chain 3 (--junk 8 --it_max 6, 10 threads, alone, 36000 s cap), walk_check.py (converged, |F| < 1e-12, Delta within
# 1e-6 of the M 320 row of the table), a push. A miss ends the walk. A rerun skips what a point already has: its finished json, its start.
# systemd-run --user --unit=i1153walkj bash run_walk384j.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
S=$LIVE/I1153-dh610/nh
O=$S/cont384j
PY=$HOME/Source/venv-1153/bin/python3
CAP=36000
TABLE=$O/delta_tilted_lowD_b9389911e.csv
log() { echo "$(date -u '+%F %T') UTC $*" >> $O/run.out; }
for u in i1153junk3 i1153ab320v1274 i1153ab320v1153 i1153nh16t10 i1153nh16; do
  systemctl --user is-active -q $u && { log "unit $u active: not starting"; exit 3; }
done
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
REV=$(git rev-parse --short=8 HEAD)
ZS=($S/junk/B/junkB_D3.0184_M384.npz $S/junk/A/junkA_D3.0193_M384.npz $S/cont384/states/nh_D3.0202_M384.npz $S/cont384/states/nh_D3.0211_M384.npz)
for z in "${ZS[@]}"; do [ -e $z ] || { log "missing $z"; exit 3; }; done
mkdir -p $O/logs
$PY -I $O/walk_check.py --selftest >> $O/run.out 2>&1 || { log "walk_check selftest failed: stop"; exit 4; }
log "walk start, rev $REV, venv-1153 with the overlay for the pilots"
for D in 3.0180 3.0170 3.0160 3.0155 3.0150; do
  P=$O/D$D
  t=c${D//./}
  mkdir -p $P
  [ -e $P/README.md ] || cat > $P/README.md <<EOF
# I1153-dh610/nh/cont384j/D$D: the M 384 walk with --junk 8 at D $D

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 16:12 UTC, 13 Dec 2026).
Start built by march_rn.py --build (controls sign and zero first, each exits 1) from $(for z in "${ZS[@]}"; do basename $z; done | tr '\n' ' '),
then pilot.py --junk 8 --it_max 6 --start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, alone, worktree choptuik-1153-nh at $REV.
Script run_walk384j.sh, forecasts and scoring desk_cont384j.md, check walk_check.py (M 320 row of delta_tilted_lowD_b9389911e.csv).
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
  $PY -I $O/walk_check.py ${RJ[0]} $D $TABLE >> $O/run.out 2>&1 || { log "point $D MISS: the check failed: the walk ends"; exit 7; }
  NPZ=($P/cj${D//./}_D*_M384.npz)
  [ -e "${NPZ[0]}" ] || { log "point $D MISS: no converged state: the walk ends"; exit 7; }
  log "point $D PASS, state ${NPZ[0]##*/}"
  ZS=(${NPZ[0]} "${ZS[@]}")
  bash $HOME/Source/scratch1153/pushraw.sh I1153-dh610/nh/cont384j "I1153-dh610: cont384j D $D, M 384 --junk walk point" >> $O/run.out 2>&1 \
    || log "push after $D failed (the walk goes on)"
done
log "walk end: all five points passed"
