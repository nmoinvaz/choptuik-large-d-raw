#!/bin/bash
# #1153 h22, D 3.01425 on the half-node chart (t5's hc m366, 15 Dec 2026): built from the 3.0145f state 5 (z1), the 3.01475f floor state (z2), the 3.0150 floor
# state (z3) and the node_half'd 3.0155 (z4), and solved at window 24 with the flags of run_h22_s3i_from475f.sh (the recipe shifted down one point), beside the
# gamma job of #1274 with no pause. Only the cap differs: 100000 s, since a call takes 10500 to 12800 s while gamma's factor runs. Output in D3.01425f.
# systemd-run --user --unit=i1153h22k bash run_h22_s3k_d301425f.sh   (SMAX and ITMAX override --start_max and --it_max; a finished start is reused)
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
S=$LIVE/I1153-dh610/nh
H=${H7:-$S/h22}
PY=$HOME/Source/venv-1153/bin/python3
PILOT=i1153/pilot_3841a12a.py
OV=$HOME/Source/scratch1153/overlay_floor
FLOOR=${FLOOR:-1e-12}
D=${D:-3.01425}
EDGE=${EDGE:-8}
W=${W:-24}
CAP=${CAP:-100000}
SMAX=${SMAX:-1e-2}
ITMAX=${ITMAX:-6}
P=$H/D${D}f
t=h${D//./}f
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
if [ -n "${DRY:-}" ]; then log() { echo "LOG $*"; }; fi
for u in i1153h22e i1153h22d i1153h22f i1153h22g i1153h22g6 i1153h22g7 i1153h22h i1153junk3 i1153w16; do
  systemctl --user is-active -q $u && { log "D $D: unit $u active: not starting"; exit 3; }
done
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
ZS=($H/D3.0145f/cj30145fh22_D3.0145_M384_state5.npz $H/D3.01475f/cj301475fh22_D3.014750_M384_fail.npz
    $H/D3.0150/cj30150h22_D3.0150_M384_fail.npz $H/conv/cj30155h22c_D3.0155_M384.npz)
for z in "${ZS[@]}"; do [ -f $z ] || { log "D $D: no state $z"; exit 3; }; done
if [ -n "${DRY:-}" ]; then echo "plan D $D tag $t cap $CAP Z: ${ZS[*]}"; exit 0; fi
mkdir -p $P $H/logs
[ -e $P/README.md ] || cat > $P/README.md <<EOF
# I1153-dh610/nh/h22/D${D}f: D $D from the 3.0145f state 5, M 384 --junk $W --junk_edge $EDGE --junk_sigma_floor $FLOOR, 22 nodes

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc m366, 15 Dec 2026, after D 3.0145f).
The recipe of D3.0145f (run_h22_s3i_from475f.sh) one point down: the start is built by march_rn.py --build (controls sign and zero first, each exits 1) from
$(for z in "${ZS[@]}"; do basename $z; done | tr '\n' ' '),
then pilot_3841a12a.py (main 3841a12a's pilot.py and driver.py over venv-1153's kernel) --junk $W --junk_edge $EDGE --junk_sigma_floor $FLOOR --it_max 6
--start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, beside the gamma job of #1274 (no pause), timeout $CAP s. The script forms no M change: the result is
Delta and |F|, and the M 320 reference at $D (no row exists) is the quartic fit of the five M 320 rows 3.0130 to 3.0150. Script run_h22_s3k_d301425f.sh.
Forecasts and scoring desk_h22.md.
EOF
START=($P/${t}qs_D*_M384.npz)
if [ ! -e "${START[0]}" ]; then
  for mu in sign zero; do
    nice -n 10 $PY -u i1153/march_rn.py --build $P ${ZS[0]} ${ZS[1]} ${ZS[2]} $D --tag ${t}_$mu --threads 10 --mutate $mu \
      --delta0 quad --hold_k 60 --z4 ${ZS[3]} --refs $LIVE-push > $P/${t}_${mu}_build.out 2>&1
    rc=$?; log "D $D control $mu rc $rc (must be 1)"
    [ $rc = 1 ] || { log "D $D: control $mu did not fail: stop"; exit 5; }
  done
  nice -n 10 $PY -u i1153/march_rn.py --build $P ${ZS[0]} ${ZS[1]} ${ZS[2]} $D --tag ${t}q --threads 10 --delta0 quad \
    --hold_k 60 --z4 ${ZS[3]} --refs $LIVE-push > $P/${t}q_build.out 2>&1
  rc=$?; log "D $D build rc $rc"
  [ $rc = 0 ] || { log "D $D: the build failed: stop"; exit 6; }
  START=($P/${t}qs_D*_M384.npz)
fi
[ -e "${START[0]}" ] || { log "D $D: no start state: stop"; exit 6; }
nice -n 10 $PY -u $S/cont384/blockF.py ${START[0]} --threads 10 --out $P/blockF_$D.md > $H/logs/blockF_${D}f.out 2>&1
log "D $D blockF rc $?"
log "D $D pilot start, junk $W, junk_edge $EDGE, start_max $SMAX, it_max $ITMAX, timeout $CAP s"
PYTHONPATH=$OV timeout $CAP nice -n 10 $PY -u $PILOT ${START[0]} $P --tag cj${D//./}fh22 \
  --threads 10 --start_max $SMAX --tol 1e-12 --floor_cut 10 --junk $W --junk_edge $EDGE --it_max $ITMAX --junk_sigma_floor $FLOOR >> $H/logs/${D}f.out 2>&1
log "D $D pilot end rc $?"
JL=($P/cj${D//./}fh22_D*_M384.jsonl)
[ -e "${JL[0]}" ] || { log "D $D: no jsonl"; exit 7; }
$PY -I - ${JL[0]} >> $H/run.out 2>&1 <<'EOF'
import json, sys
recs = [json.loads(l) for l in open(sys.argv[1])]
st = [r for r in recs if "F" in r]
print(f"D {sys.argv[1].split('_D')[1].split('_')[0]}: |F| per state {[f'{r['F']:.2e}' for r in st]}, Delta {st[-1].get('Delta_str')}, "
      f"lam per call {[r.get('lam') for r in recs if 'lam' in r]}, dz_full per call {[round(r['dz_full'], 3) for r in recs if 'dz_full' in r]}")
EOF
RJ=($P/cj${D//./}fh22_D*_M384.json)
[ -e "${RJ[0]}" ] || log "D $D: no result json (the pilot was ended by a stop rule or SIGTERM)"
$PY -I $H/window_log.py ${JL[0]} >> $H/run.out 2>&1
log "D $D end"
