#!/bin/bash
# #1153 h22 stage 3, the half step (t5's hc 13:3x UTC 14 Dec 2026): D 3.01475 from the 22-node 3.0150 floor state, after D 3.0145's call 1 made
# no progress (lam 1/512, dz_full 2184). The recipe of run_h22_s3e_walk.sh at one point: the two build controls (each exits 1), the build from the
# 22-node 3.0150 state and the node_half'd 3.0155, 3.0160, 3.0170 (conv/, made by chain 5), blockF, the pilot (--junk W --junk_edge 8 --it_max 6
# --start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, alone, 36000 s cap). No walk_check3: the table has no M 320 row at 3.01475, so the
# result is Delta and |F| only. Stop rule written by t5: call 1 with lam <= 1/8 and dz_full above 10 ends the walk below 3.015 (read by hand).
# systemd-run --user --unit=i1153h22f bash run_h22_s3f_half.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
S=$LIVE/I1153-dh610/nh
H=$S/h22
PY=$HOME/Source/venv-1153/bin/python3
PILOT=i1153/pilot_4348563d.py
D=${D:-3.01475}
EDGE=${EDGE:-8}
W=${W:-24}
CAP=36000
P=$H/D$D
t=h${D//./}
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
if [ -n "${DRY:-}" ]; then log() { echo "LOG $*"; }; fi
for u in i1153h22e i1153h22d i1153junk3 i1153w16; do
  systemctl --user is-active -q $u && { log "half step: unit $u active: not starting"; exit 3; }
done
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
Z1=$H/D3.0150/cj30150h22_D3.0150_M384_fail.npz
ZS=($Z1 $H/conv/cj30155h22c_D3.0155_M384.npz $H/conv/cj30160h22c_D3.0160_M384.npz $H/conv/cj30170h22c_D3.0170_M384.npz)
for z in "${ZS[@]}"; do [ -f $z ] || { log "half step: no state $z"; exit 3; }; done
if [ -n "${DRY:-}" ]; then echo "plan D $D tag $t Z: ${ZS[*]}"; exit 0; fi
mkdir -p $P $H/logs
[ -e $P/README.md ] || cat > $P/README.md <<EOF
# I1153-dh610/nh/h22/D$D: the half step, M 384 --junk $W --junk_edge $EDGE, 22 nodes at D $D

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 14 Dec 2026, after D 3.0145's call 1).
D 3.0145's first call made no progress (lam 1/512, dz_full 2184, |F| 2.115e-3), so this point takes half the step from the 22-node 3.0150 floor state.
Start built by march_rn.py --build (controls sign and zero first, each exits 1) from $(for z in "${ZS[@]}"; do basename $z; done | tr '\n' ' '),
then pilot_4348563d.py --junk $W --junk_edge $EDGE --it_max 6 --start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, alone, worktree choptuik-1153-nh.
Script run_h22_s3f_half.sh. No M 320 row of the table at this D: the result is Delta and |F| only. Forecasts and scoring desk_h22.md.
EOF
START=($P/${t}qs_D*_M384.npz)
if [ ! -e "${START[0]}" ]; then
  for mu in sign zero; do
    nice -n 10 $PY -u i1153/march_rn.py --build $P ${ZS[0]} ${ZS[1]} ${ZS[2]} $D --tag ${t}_$mu --threads 10 --mutate $mu \
      --delta0 quad --hold_k 60 --z4 ${ZS[3]} --refs $LIVE-push > $P/${t}_${mu}_build.out 2>&1
    rc=$?; log "D $D half step control $mu rc $rc (must be 1)"
    [ $rc = 1 ] || { log "D $D half step: control $mu did not fail: stop"; exit 5; }
  done
  nice -n 10 $PY -u i1153/march_rn.py --build $P ${ZS[0]} ${ZS[1]} ${ZS[2]} $D --tag ${t}q --threads 10 --delta0 quad \
    --hold_k 60 --z4 ${ZS[3]} --refs $LIVE-push > $P/${t}q_build.out 2>&1
  rc=$?; log "D $D half step build rc $rc"
  [ $rc = 0 ] || { log "D $D half step: the build failed: stop"; exit 6; }
  START=($P/${t}qs_D*_M384.npz)
fi
[ -e "${START[0]}" ] || { log "D $D half step: no start state: stop"; exit 6; }
nice -n 10 $PY -u $S/cont384/blockF.py ${START[0]} --threads 10 --out $P/blockF_$D.md > $H/logs/blockF_$D.out 2>&1
log "D $D half step blockF rc $?"
log "D $D half step pilot start, junk $W, junk_edge $EDGE, timeout $CAP s"
PYTHONPATH=$HOME/Source/scratch1153/overlay timeout $CAP nice -n 10 $PY -u $PILOT ${START[0]} $P --tag cj${D//./}h22 \
  --threads 10 --start_max 1e-2 --tol 1e-12 --floor_cut 10 --junk $W --junk_edge $EDGE --it_max 6 >> $H/logs/$D.out 2>&1
log "D $D half step pilot end rc $?"
RJ=($P/cj${D//./}h22_D*_M384.json); JL=($P/cj${D//./}h22_D*_M384.jsonl)
[ -e "${RJ[0]}" ] || { log "D $D half step: no result json"; exit 7; }
$PY -I - ${RJ[0]} ${JL[0]} >> $H/run.out 2>&1 <<'EOF'
import json, sys
p = json.load(open(sys.argv[1]))
recs = [json.loads(l) for l in open(sys.argv[2])]
print(f"D {p['D']} half step: converged {p['converged']} (reason {p['reason']}, {p['steps_taken']} steps, |F| {p['F']:.3e}), Delta {p['Delta_str']}, "
      f"|F| per state {[f'{r['F']:.2e}' for r in recs if 'F' in r]}, lam per call {[r.get('lam') for r in recs if 'lam' in r]}, "
      f"dz_full per call {[round(r['dz_full'], 3) for r in recs if 'dz_full' in r]}")
EOF
$PY -I $H/window_log.py ${JL[0]} >> $H/run.out 2>&1
log "D $D half step end"
