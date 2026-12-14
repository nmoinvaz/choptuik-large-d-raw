#!/bin/bash
# t5's 00:57 order: when q stops, the block diagnostic on q's 8 threads: planted check, q's stopped residual, q's copy step
S=$HOME/Source/i1274-scratch; R=$HOME/Source/raw-1274/I1153-mm5/frontier; F=$R/fblocks; Q=$R/D3.010890625q
Z=$R/D3.01090625cg/nh31090625cgr_D3.010906_M320.npz
D0=2.0786082394041329322782584732424669790307063468962
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
while pgrep -f "tag nh310890625q " > /dev/null; do sleep 15; done
log "q's pilot stopped"
for i in $(seq 1 24); do grep -q "chain check:" $Q/probe_stop.txt && break; sleep 5; done
if grep -q "chain check: yes" $Q/probe_stop.txt; then log "q passed its gate and converged, its replan runs: fblocks not started"; exit 0; fi
if pgrep -f "tag nh310890625qr " > /dev/null; then log "q's replan runs: fblocks not started"; exit 0; fi
log "q stopped without a replan: starting"
sha=$(shasum -a 256 $HOME/Source/choptuik-1153m/hp/i1153/fblocks.py | cut -d' ' -f1); log "fblocks.py sha256 $sha"
NICE=10 bash $S/fb.sh $F/plant6.out $Z --threads 8 --mutate=plant:6; rc1=$?
NICE=10 bash $S/fb.sh $F/noplant6.out $Z --threads 8 --mutate=noplant:6; rc2=$?
log "planted check: plant:6 exit $rc1 (must be 0), noplant:6 exit $rc2 (must be 1)"
if [ $rc1 -ne 0 ] || [ $rc2 -ne 1 ]; then log "STOP: the planted check or its control differs, runs 2 and 3 not started"; exit 0; fi
QF=$Q/nh310890625q_D3.010891_M320_fail.npz
[ -f $QF ] || QF=$Q/nh310890625q_D3.010891_M320_ckpt.npz
log "run 2 on $(basename $QF)"
NICE=10 bash $S/fb.sh $F/qstop.out $QF --threads 8; log "run 2 exit $?"
log "run 3: the step at q's copy start"
NICE=10 bash $S/fb.sh $F/qstep.out $Z --D 3.010890625 --Delta0 $D0 --threads 8 --step; log "run 3 exit $?"
log "fblocks chain done"
