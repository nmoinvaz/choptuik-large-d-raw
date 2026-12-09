#!/bin/bash
# #1222 Amendment 4, segment 2: R-seqt (the stored 17-pc, central 2^-210, the stop on the true residual), then trueres on its
# step (and on the last judged iterate when the solve ended on the product cap) and on s_At - s_seqt, then the control, then
# check_1222d.py over both runs. The run and trueres scripts refuse to start unless i1231-lift is inactive (exit 7) and when
# the end would pass the 6 h cap (exit 6).
#   systemd-run --user --unit=i1222d2 --collect bash seg2_1222d.sh
R=/home/nathan/Source/choptuik-large-d-raw/I1222-dh170
log() { echo "$(date -u '+%F %T UTC') $*" >> $R/seg2d.log; }
T=/home/nathan/Source/choptuik-large-d-raw-push/I1098-dh170/ladder/D10000/tail_a/release_ls_h17_D10000.0000_pc.npz
log "segment 2 start"
$R/run_1222d.sh R_seqt $T 11500 893da076 1 14000; RC=$?; log "R_seqt rc $RC"; [ $RC = 0 ] || exit 51
S=$(jq -r 'select(.event=="solve") | "\(.true_converged) \(.true_stalled) \(.judges)"' $R/R_seqt/nk.jsonl | tail -1)
log "R_seqt solve: true_converged true_stalled judges = $S"
set -- $S
IT="Seqt=R_seqt/step_final.npz,AtSeqt=R_At/step_final.npz~R_seqt/step_final.npz"
if [ "$1" != true ] && [ "$2" != true ] && [ "$3" -gt 0 ] 2>/dev/null; then IT="$IT,Seqtj=R_seqt/step_j$(( $3 - 1 )).npz"; fi
$R/trueres_1222d.sh 3000 "$IT" c210,c130; RC=$?; log "trueres Seqt rc $RC"; [ $RC = 0 ] || exit 52
$R/trueres_1222d.sh 700 "Seqtctl=R_seqt/step_final.npz@1.001"; RC=$?; log "trueres Seqtctl rc $RC"; [ $RC = 0 ] || exit 53
python3 $R/check_1222d.py --raw=$R > $R/end_1222d.out 2>&1; RC=$?; echo "END $RC" > $R/end_d.txt; log "check rc $RC"; cat $R/end_1222d.out >> $R/seg2d.log
exit 0
