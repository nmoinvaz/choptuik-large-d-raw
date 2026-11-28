#!/bin/bash
# #1112 case (v) on dh610 (coordinator, 2026-11-28): R1 (k_c 127, D 23.0, kappa 0.5) chord-re-solved onto R2's 8351-step
# map, its root against R2's 0.117824909; a control map at kappa 0.34. Code wip/i1101-weakdir 0ee1d95d, Rust block 12.
{
D=$HOME/Source/i1112; mkdir -p $D; cd $D || exit 1
LV=$HOME/Source/choptuik-large-d-raw-1088a-live
WT=$HOME/Source/choptuik-ell1fast/solver/matter
PY=$HOME/Source/venv-i1058/bin/python
log() { echo "$(date -u '+%H:%M:%S') $*" >> $D/run.log; }
git -C $LV fetch -q origin
get() { git -C $LV show origin/main:$1 > $D/$2 && [ "$(git -C $LV hash-object --no-filters $D/$2 | cut -c1-8)" = "$3" ] || { log "input $1: blob differs"; exit 1; }; }
get I1025-macm3/kc87_leg_lambda/23.0_r1k050/in/sol_l1kc127k050m3_D23.0000.npy sol_l1kc127k050m3_D23.0000.npy 0124dbd2
get I1025-macm3/kc87_leg_lambda/23.0_r1k050/in/l1kc127k050m3.jsonl l1kc127k050m3.jsonl 944a8179
log "start; worktree $(git -C $WT log --oneline -1 | cut -c1-8)"
cd $WT || exit 1
export OPENBLAS_NUM_THREADS=6 OMP_NUM_THREADS=6
R=$D/l1kc127k050m3.jsonl; Z=$D/sol_l1kc127k050m3_D23.0000.npy
nice -n 10 timeout 10800 $PY i1101_weakdir.py jac $R $Z 23.0 $D/jac_r1.npz --pin=0124dbd2,944a8179 > $D/jac.log 2>&1; log "jac rc $?"
nice -n 10 timeout 3600 $PY i1101_weakdir.py svd $D/jac_r1.npz $D/svd_r1.npz > $D/svd.log 2>&1; log "svd rc $?"
for k in 0.35 0.34; do
  nice -n 10 timeout 3600 $PY i1101_weakdir.py chord $D/svd_r1.npz $R $Z 23.0 kappa=$k $D/sol_r1to${k}_D23.0000.npy > $D/chord_$k.log 2>&1
  log "chord kappa $k rc $?: $(grep -o '"steps": [0-9]*' $D/sol_r1to${k}_D23.0000.map.json) $(grep -o '"F": [0-9.e+-]*' $D/sol_r1to${k}_D23.0000.map.json)"
done
grep -q '"steps": 8351' $D/sol_r1to0.35_D23.0000.map.json || { log "bar 1: not 8351 steps; stop"; exit 2; }
grep -q '"steps": 8351' $D/sol_r1to0.34_D23.0000.map.json && { log "bar 2: the control gives 8351; stop"; exit 2; }
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=6
nice -n 10 timeout 28800 $PY i1101_weakdir.py root $D/sol_r1to0.35_D23.0000.npy 0.110 0.135 $D/root_v.jsonl --tol=1e-6 --b12=rust --b12_threads=6 > $D/root.log 2>&1
r=$?; log "root rc $r: $(tail -1 $D/root_v.jsonl | cut -c1-300)"
log "job rc $r"
exit
}
