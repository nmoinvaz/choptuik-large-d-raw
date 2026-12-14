#!/bin/bash
# #1153 h22, the f64g call (t5's hc 14 Dec 2026, after the floor A/B started): ONE junk call on state 0 of D3.01475f (the end of call 3 of D3.01475)
# with --jac f64g, GMRES on exact products preconditioned by the f64 LU, and no floor; the other flags as the A/B's (main 2c5abb04f's pilot.py, which also logs the
# line search's trials, and main 3841a12a's driver.py, the same at 2c5abb04f, over venv-1153's kernel). Started only when the A/B has ended or been stopped (its cut under 2): one heavy job at a time. The record holds
# products, gmres_converged and changes (the first entry is the f64 step, 1.0; the next, the first correction relative to the step), and dz_full is the
# refined step's norm, to compare with the A/B call 1's (the f64 step's); trials holds each line-search trial's lam and |F|_2.
# systemd-run --user --unit=i1153h22j bash run_h22_s3j_f64g.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
S=$LIVE/I1153-dh610/nh
H=${H7:-$S/h22}
PY=$HOME/Source/venv-1153/bin/python3
PILOT=i1153/pilot_2c5abb04f.py
OV=$HOME/Source/scratch1153/overlay_floor
D=${D:-3.01475}
EDGE=${EDGE:-8}
W=${W:-24}
CAP=${CAP:-36000}
UNITS=${UNITS:-"i1153h22e i1153h22d i1153h22f i1153h22g i1153h22g6 i1153h22g7 i1153h22h i1153junk3 i1153w16"}
R=$H/D${D}f
P=$H/D${D}g
SRC=$R/h${D//./}fs3_D${D}0_M384.npz
START=$P/h${D//./}gs3_D${D}0_M384.npz
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
if [ -n "${DRY:-}" ]; then log() { echo "LOG $*"; }; fi
for u in $UNITS; do
  systemctl --user is-active -q $u && { log "f64g call: unit $u active: not starting"; exit 3; }
done
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
[ -f $SRC ] || { log "f64g call: no start state $SRC"; exit 3; }
if [ -n "${DRY:-}" ]; then echo "plan D $D f64g call from $SRC, copy $START, tag cj${D//./}gh22, overlay $OV, out $P"; exit 0; fi
mkdir -p $P $H/logs
[ -e $P/README.md ] || cat > $P/README.md <<EOF2
# I1153-dh610/nh/h22/D${D}g: one junk call at D $D with --jac f64g, M 384 --junk $W --junk_edge $EDGE, no floor

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 14 Dec 2026, on top of the floor A/B).
State 0 of D${D}f (the end of call 3 of D3.01475, |F| 1.679e-6), one call (--it_max 1) with --jac f64g: the f64 LU's step refined by GMRES on exact
products J v (driver.GMRES: at most 30 products, step_tol 1e-10, confirm 1), then the junk removal, --junk $W --junk_edge $EDGE, no --junk_sigma_floor.
The question: is the f64 LU the limit (a correction near the step's size) or the nonlinearity (a small one)? Reference: mm5's f64g call at M 320,
D 3.010875 (I1153-mm5/frontier/D3.010875g): products 2, changes [1.0, 2.54e-11], 40 s a product. Pilot pilot_2c5abb04f.py (main 2c5abb04f, with the line search's trials), driver of main 3841a12a over
venv-1153's kernel, --start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, alone. Script run_h22_s3j_f64g.sh. Forecast and scoring desk_h22.md.
EOF2
[ -e $START ] || cp $SRC $START
log "D $D f64g call pilot start, junk $W, junk_edge $EDGE, jac f64g, timeout $CAP s"
PYTHONPATH=$OV timeout $CAP nice -n 10 $PY -u $PILOT $START $P --tag cj${D//./}gh22 \
  --threads 10 --start_max 1e-2 --tol 1e-12 --floor_cut 10 --junk $W --junk_edge $EDGE --it_max 1 --jac f64g >> $H/logs/${D}g.out 2>&1
log "D $D f64g call pilot end rc $?"
JL=($P/cj${D//./}gh22_D*_M384.jsonl)
[ -e "${JL[0]}" ] || { log "D $D f64g call: no jsonl"; exit 7; }
$PY -I - ${JL[0]} >> $H/run.out 2>&1 <<'PYEOF'
import json, sys
recs = [json.loads(l) for l in open(sys.argv[1])]
st = [r for r in recs if "F" in r]
call = [r for r in st if r.get("it", 0) >= 1]
if not call:
    print("f64g call: no accepted call in the jsonl"); sys.exit(1)
r = call[-1]
ok = r.get("products", 0) >= 2 and r.get("t_prod", 0) > 0
print(f"f64g call: |F| {st[0]['F']:.3e} -> {r['F']:.3e}, lam {r.get('lam')}, dz_full {r.get('dz_full')}, dz {r.get('dz')}, junk {r.get('junk')}, "
      f"trials {[(t['lam'], round(t['F2'], 9), round(t['F2_0'], 9)) for t in r.get('trials', [])]}, products {r.get('products')}, converged {r.get('gmres_converged')}, changes {r.get('changes')}, t_prod {r.get('t_prod')}, t_call {r.get('t_call')}, "
      f"the GMRES ran: {'yes' if ok else 'NO (control: jac f64g was not applied)'}")
sys.exit(0 if ok else 1)
PYEOF
log "D $D f64g call end"
