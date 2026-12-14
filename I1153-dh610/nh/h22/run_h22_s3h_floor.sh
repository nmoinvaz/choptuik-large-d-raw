#!/bin/bash
# #1153 h22, the junk_sigma_floor A/B (t5's hc 14 Dec 2026, after call 2 of D 3.01475): D 3.01475 restarted from the end of call 3 of the run without the
# floor (run_h22_s3f_half.sh, D3.01475), with main 3841a12a's pilot.py (pilot_3841a12a.py) and driver.py (overlay_floor, on venv-1153's kernel, the one the
# walk used) and --junk_sigma_floor, the other flags as there. A fresh run in D3.01475f from that checkpoint as a start state: the flag changes the
# checkpoint's fingerprint. Stop rule of t5, read by hand: call 1 with a cut under 2 ends the A/B and is reported.
# systemd-run --user --unit=i1153h22h bash run_h22_s3h_floor.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
S=$LIVE/I1153-dh610/nh
H=${H7:-$S/h22}
PY=$HOME/Source/venv-1153/bin/python3
PILOT=i1153/pilot_3841a12a.py
OV=$HOME/Source/scratch1153/overlay_floor
D=${D:-3.01475}
EDGE=${EDGE:-8}
W=${W:-24}
FLOOR=${FLOOR:-1e-12}
NEEDIT=${NEEDIT:-3}
CAP=36000
R=$H/D$D
P=$H/D${D}f
CK=$R/cj${D//./}h22_D${D}0_M384_ckpt.npz
JL0=$R/cj${D//./}h22_D${D}0_M384.jsonl
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
if [ -n "${DRY:-}" ]; then log() { echo "LOG $*"; }; fi
for u in i1153h22e i1153h22d i1153h22f i1153h22g i1153h22g6 i1153junk3 i1153w16; do
  systemctl --user is-active -q $u && { log "floor A/B: unit $u active: not starting"; exit 3; }
done
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
[ -f $CK ] && [ -f $JL0 ] || { log "floor A/B: no checkpoint or jsonl of D $D"; exit 3; }
# the checkpoint must be the end of call $NEEDIT: its call count and last |F| are the jsonl's last state's
PYTHONPATH=$PWD:$PWD/i1153 $PY - $CK $JL0 $NEEDIT <<'PYEOF'
import json, sys
import lowD_dd
zh, zl, mc = lowD_dd.load(sys.argv[1])
st = [json.loads(l) for l in open(sys.argv[2])]
st = [r for r in st if "Delta_str" in r and "F" in r]
need = int(sys.argv[3])
ok = mc.get("it") == need and len(st) == need + 1 and abs(mc["Fs"][-1] - st[-1]["F"]) <= 1e-12 * st[-1]["F"]
print(f"checkpoint: it {mc.get('it')} (want {need}), {len(st)} states in the jsonl, last |F| {mc['Fs'][-1]:.6e} against the jsonl's {st[-1]['F']:.6e}: "
      f"{'ok' if ok else 'MISMATCH'}")
sys.exit(0 if ok else 1)
PYEOF
rc=$?; log "floor A/B: checkpoint check rc $rc"
[ $rc = 0 ] || exit 5
START=$P/h${D//./}fs${NEEDIT}_D${D}0_M384.npz
if [ -n "${DRY:-}" ]; then echo "plan D $D from $CK, start $START, tag cj${D//./}fh22, floor $FLOOR, overlay $OV"; exit 0; fi
mkdir -p $P $H/logs
[ -e $P/README.md ] || cat > $P/README.md <<EOF2
# I1153-dh610/nh/h22/D${D}f: D $D from the end of call $NEEDIT of D3.01475, M 384 --junk $W --junk_edge $EDGE --junk_sigma_floor $FLOOR

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 14 Dec 2026, after call 2 of D3.01475).
D3.01475 (no floor) kept three directions with sigma 2e-15 to 5e-17 and Delta content in call 2, whose vectors are rounding. This run restarts from the
checkpoint of its call $NEEDIT with main 3841a12a's pilot.py and driver.py (the walk's driver differs only in timing bookkeeping) over venv-1153's kernel,
and --junk_sigma_floor $FLOOR, which removes every weak direction below it whatever its Delta content; the other flags as there: --start_max 1e-2
--tol 1e-12 --floor_cut 10 --it_max 6, 10 threads, alone, worktree choptuik-1153-nh. Start state: $(basename $CK), copied. Stop rule: call 1 with a cut
under 2 ends the A/B. Script run_h22_s3h_floor.sh. Delta and |F| only: the table has no M 320 row at this D. Forecasts and scoring desk_h22.md.
EOF2
[ -e $START ] || cp $CK $START
log "D $D floor A/B pilot start from $(basename $CK), junk $W, junk_edge $EDGE, junk_sigma_floor $FLOOR, timeout $CAP s"
PYTHONPATH=$OV timeout $CAP nice -n 10 $PY -u $PILOT $START $P --tag cj${D//./}fh22 \
  --threads 10 --start_max 1e-2 --tol 1e-12 --floor_cut 10 --junk $W --junk_edge $EDGE --it_max 6 --junk_sigma_floor $FLOOR >> $H/logs/${D}f.out 2>&1
log "D $D floor A/B pilot end rc $?"
RJ=($P/cj${D//./}fh22_D*_M384.json); JL=($P/cj${D//./}fh22_D*_M384.jsonl)
[ -e "${RJ[0]}" ] || { log "D $D floor A/B: no result json"; exit 7; }
$PY -I - ${RJ[0]} ${JL[0]} >> $H/run.out 2>&1 <<'PYEOF'
import json, sys
p = json.load(open(sys.argv[1]))
recs = [json.loads(l) for l in open(sys.argv[2])]
print(f"D {p['D']} floor A/B: converged {p['converged']} (reason {p['reason']}, {p['steps_taken']} steps, |F| {p['F']:.3e}), Delta {p['Delta_str']}, "
      f"|F| per state {[f'{r['F']:.2e}' for r in recs if 'F' in r]}, lam per call {[r.get('lam') for r in recs if 'lam' in r]}, "
      f"dz_full per call {[round(r['dz_full'], 3) for r in recs if 'dz_full' in r]}, junk per call {[r.get('junk') for r in recs if 'junk' in r]}")
PYEOF
$PY -I $H/window_log.py ${JL[0]} >> $H/run.out 2>&1
log "D $D floor A/B end"
