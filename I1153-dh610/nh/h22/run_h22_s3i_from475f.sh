#!/bin/bash
# #1153 h22, 3.0145 from the floor A/B (t5's hc 14 Dec 2026): after D 3.01475 restarted with --junk_sigma_floor (run_h22_s3h_floor.sh, D3.01475f) ends converged
# or at a floor that passes h22_floor_gate.py (v4), D 3.0145 is built from its state (z1), the 22-node 3.0150 floor state (z2) and the node_half'd 3.0155 (z3)
# and 3.0160 (z4), and solved at window 24 with the flags of stage 3 and the floor, main 3841a12a's pilot and driver over venv-1153's kernel. Output in D3.0145f
# (D3.0145 holds the missed first try). Delta and |F| only: the table's M 320 row at 3.0145 is read by hand. Controls as in the half step.
# systemd-run --user --unit=i1153h22i bash run_h22_s3i_from475f.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
S=$LIVE/I1153-dh610/nh
H=${H7:-$S/h22}
PY=$HOME/Source/venv-1153/bin/python3
PILOT=i1153/pilot_3841a12a.py
OV=$HOME/Source/scratch1153/overlay_floor
FLOOR=${FLOOR:-1e-12}
D=${D:-3.0145}
EDGE=${EDGE:-8}
W=${W:-24}
CAP=36000
P=$H/D${D}f
t=h${D//./}f
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
if [ -n "${DRY:-}" ]; then log() { echo "LOG $*"; }; fi
for u in i1153h22e i1153h22d i1153h22f i1153h22g i1153h22g6 i1153h22h i1153junk3 i1153w16; do
  systemctl --user is-active -q $u && { log "from 3.01475f: unit $u active: not starting"; exit 3; }
done
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
Z1=($H/D3.01475f/cj301475fh22_D3.014750_M384.npz)
[ -f "${Z1[0]}" ] || Z1=(${Z1[0]%.npz}_fail.npz)   # the floor state, when the gate passed it
Z2=$H/D3.0150/cj30150h22_D3.0150_M384_fail.npz
ZS=(${Z1[0]} $Z2 $H/conv/cj30155h22c_D3.0155_M384.npz $H/conv/cj30160h22c_D3.0160_M384.npz)
for z in "${ZS[@]}"; do [ -f $z ] || { log "from 3.01475f: no state $z"; exit 3; }; done
if [ -n "${DRY:-}" ]; then echo "plan D $D tag $t Z: ${ZS[*]}"; exit 0; fi
mkdir -p $P $H/logs
[ -e $P/README.md ] || cat > $P/README.md <<EOF
# I1153-dh610/nh/h22/D${D}f: D $D from the 3.01475f state, M 384 --junk $W --junk_edge $EDGE --junk_sigma_floor $FLOOR, 22 nodes

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 14 Dec 2026, after D 3.0145's call 1).
D 3.0145's first try (D3.0145, 22-node 3.0150 floor state as z1) ended at stop_lam with |F| 2.05e-3, so this try builds from the D 3.01475 state of the
floor A/B (D3.01475f), and removes every weak direction below sigma $FLOOR (main 3841a12a's pilot.py and driver.py over venv-1153's kernel).
Start built by march_rn.py --build (controls sign and zero first, each exits 1) from $(for z in "${ZS[@]}"; do basename $z; done | tr '\n' ' '),
then pilot_3841a12a.py --junk $W --junk_edge $EDGE --junk_sigma_floor $FLOOR --it_max 6 --start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, alone, worktree choptuik-1153-nh.
Script run_h22_s3i_from475f.sh. The script forms no M change: the result is Delta and |F|, and the M 320 row is read by hand. Forecasts and scoring desk_h22.md.
EOF
START=($P/${t}qs_D*_M384.npz)
if [ ! -e "${START[0]}" ]; then
  for mu in sign zero; do
    nice -n 10 $PY -u i1153/march_rn.py --build $P ${ZS[0]} ${ZS[1]} ${ZS[2]} $D --tag ${t}_$mu --threads 10 --mutate $mu \
      --delta0 quad --hold_k 60 --z4 ${ZS[3]} --refs $LIVE-push > $P/${t}_${mu}_build.out 2>&1
    rc=$?; log "D $D from 3.01475f control $mu rc $rc (must be 1)"
    [ $rc = 1 ] || { log "D $D from 3.01475f: control $mu did not fail: stop"; exit 5; }
  done
  nice -n 10 $PY -u i1153/march_rn.py --build $P ${ZS[0]} ${ZS[1]} ${ZS[2]} $D --tag ${t}q --threads 10 --delta0 quad \
    --hold_k 60 --z4 ${ZS[3]} --refs $LIVE-push > $P/${t}q_build.out 2>&1
  rc=$?; log "D $D from 3.01475f build rc $rc"
  [ $rc = 0 ] || { log "D $D from 3.01475f: the build failed: stop"; exit 6; }
  START=($P/${t}qs_D*_M384.npz)
fi
[ -e "${START[0]}" ] || { log "D $D from 3.01475f: no start state: stop"; exit 6; }
nice -n 10 $PY -u $S/cont384/blockF.py ${START[0]} --threads 10 --out $P/blockF_$D.md > $H/logs/blockF_${D}f.out 2>&1
log "D $D from 3.01475f blockF rc $?"
log "D $D from 3.01475f pilot start, junk $W, junk_edge $EDGE, timeout $CAP s"
PYTHONPATH=$OV timeout $CAP nice -n 10 $PY -u $PILOT ${START[0]} $P --tag cj${D//./}fh22 \
  --threads 10 --start_max 1e-2 --tol 1e-12 --floor_cut 10 --junk $W --junk_edge $EDGE --it_max 6 --junk_sigma_floor $FLOOR >> $H/logs/${D}f.out 2>&1
log "D $D from 3.01475f pilot end rc $?"
RJ=($P/cj${D//./}fh22_D*_M384.json); JL=($P/cj${D//./}fh22_D*_M384.jsonl)
[ -e "${RJ[0]}" ] || { log "D $D from 3.01475f: no result json"; exit 7; }
$PY -I - ${RJ[0]} ${JL[0]} >> $H/run.out 2>&1 <<'EOF'
import json, sys
p = json.load(open(sys.argv[1]))
recs = [json.loads(l) for l in open(sys.argv[2])]
print(f"D {p['D']} from 3.01475f: converged {p['converged']} (reason {p['reason']}, {p['steps_taken']} steps, |F| {p['F']:.3e}), Delta {p['Delta_str']}, "
      f"|F| per state {[f'{r['F']:.2e}' for r in recs if 'F' in r]}, lam per call {[r.get('lam') for r in recs if 'lam' in r]}, "
      f"dz_full per call {[round(r['dz_full'], 3) for r in recs if 'dz_full' in r]}")
EOF
$PY -I $H/window_log.py ${JL[0]} >> $H/run.out 2>&1
log "D $D from 3.01475f end"
