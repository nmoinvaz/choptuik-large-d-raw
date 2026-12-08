#!/bin/bash
# #1222 Amendment 3b, segment 2 (t5's order after the gate: R-Ac and its trueres, then stop). The run and trueres scripts
# refuse to start unless i1231-lift is inactive (exit 7) and when the end would pass the 5 h cap (exit 6).
#   systemd-run --user --unit=i1222c2 --collect bash seg2_1222c.sh
R=/home/nathan/Source/choptuik-large-d-raw/I1222-dh170
log() { echo "$(date -u '+%F %T UTC') $*" >> $R/seg2.log; }
T=$R/A_joint/release_ls_h15-23_D10000.0000_pc.npz
log "segment 2 start"
$R/run_1222c.sh R_Ac $T 5 2300 d5b4b553 1 -1 15 4500; RC=$?; log "R_Ac rc $RC"; [ $RC = 0 ] || exit 31
$R/trueres_1222c.sh 3000 "Ac=R_Ac/step_final.npz,AAc=R_Ac/step_final.npz~R_A/step_final.npz" c210; RC=$?; log "trueres Ac rc $RC"; [ $RC = 0 ] || exit 32
$R/trueres_1222c.sh 600 "Acctl=R_Ac/step_final.npz@1.001"; RC=$?; log "trueres Acctl rc $RC"; [ $RC = 0 ] || exit 33
python3 $R/check_1222c.py --raw=$R > $R/end_1222c.out 2>&1; RC=$?; echo "END $RC" > $R/end.txt; log "check rc $RC"; cat $R/end_1222c.out >> $R/seg2.log
exit 0
