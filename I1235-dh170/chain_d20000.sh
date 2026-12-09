#!/bin/bash
# #1235 step 1: wait for the control unit, grade it (and its two mutations, which must fail), then D 20000 and its trueres.
#   systemd-run --user --unit=i1235a --collect -p MemoryMax=26G -p MemorySwapMax=0 bash chain_d20000.sh
R=/home/nathan/Source/choptuik-large-d-raw/I1235-dh170
log() { echo "$(date -u '+%F %T UTC') $*" >> $R/chain.log; }
while systemctl --user is-active --quiet i1235ctl; do sleep 20; done
python3 -I $R/check_1235.py control > $R/control/check_out.txt 2>&1; RC=$?
for m in seqt0 at; do python3 -I $R/check_1235.py control --mutate $m > $R/control/check_mut_$m.txt 2>&1; [ $? = 1 ] || { log "mutation $m did not fail"; echo "FAIL" > $R/control/check.txt; exit 21; }; done
[ $RC = 0 ] && echo PASS > $R/control/check.txt || { echo FAIL > $R/control/check.txt; log "control FAILED"; exit 22; }
log "control PASS, D 20000 start"
$R/run_far.sh 20000 0936f744 20500 25200; RC=$?; log "D 20000 run rc $RC"; [ $RC = 0 ] || exit 31
S=$(jq -r 'select(.event=="solve") | "\(.true_converged) \(.true_stalled) \(.judges)"' $R/D20000/nk.jsonl | tail -1); log "solve: true_converged true_stalled judges = $S"
set -- $S
XT=""; if [ "$1" != true ] && [ "$2" != true ] && [ "$3" -gt 0 ] 2>/dev/null; then XT="Atj=$R/D20000/step_j$(( $3 - 1 )).npz"; fi
$R/trueres_far.sh 20000 2400 "$XT"; RC=$?; log "trueres rc $RC"
python3 -I $R/check_1235.py run $R/D20000 > $R/D20000/check_out.txt 2>&1; echo "check rc $?" >> $R/D20000/check_out.txt
log "chain end"
