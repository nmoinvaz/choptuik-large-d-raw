#!/bin/bash
# #1222 Amendment 4, segment 1: R-At (A's pc, forward 2^-210, the stop on the true residual), then trueres on its step
# (and on the last judged iterate when the solve ended on the product cap), then check_1222d.py --at. The run and trueres
# scripts refuse to start unless i1231-lift is inactive (exit 7) and when the end would pass the 6 h cap (exit 6).
#   systemd-run --user --unit=i1222d1 --collect bash seg1_1222d.sh
R=/home/nathan/Source/choptuik-large-d-raw/I1222-dh170
log() { echo "$(date -u '+%F %T UTC') $*" >> $R/seg1d.log; }
T=$R/A_joint/release_ls_h15-23_D10000.0000_pc.npz
log "segment 1 start"
$R/run_1222d.sh R_At $T 8000 d5b4b553 0 10000; RC=$?; log "R_At rc $RC"; [ $RC = 0 ] || exit 41
S=$(jq -r 'select(.event=="solve") | "\(.true_converged) \(.true_stalled) \(.judges)"' $R/R_At/nk.jsonl | tail -1)
log "R_At solve: true_converged true_stalled judges = $S"
set -- $S
IT="At=R_At/step_final.npz,AtA=R_At/step_final.npz~R_A/step_final.npz"
if [ "$1" != true ] && [ "$2" != true ] && [ "$3" -gt 0 ] 2>/dev/null; then IT="$IT,Atj=R_At/step_j$(( $3 - 1 )).npz"; fi
$R/trueres_1222d.sh 3000 "$IT" f210,c130; RC=$?; log "trueres At rc $RC"; [ $RC = 0 ] || exit 42
$R/trueres_1222d.sh 700 "Atctl=R_At/step_final.npz@1.001"; RC=$?; log "trueres Atctl rc $RC"; [ $RC = 0 ] || exit 43
python3 $R/check_1222d.py --raw=$R --at > $R/at_1222d.out 2>&1; RC=$?; echo "END $RC" > $R/end_at.txt; log "check rc $RC"; cat $R/at_1222d.out >> $R/seg1d.log
exit 0
