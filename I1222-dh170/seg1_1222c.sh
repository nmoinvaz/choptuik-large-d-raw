#!/bin/bash
# #1222 Amendment 3, segment 1: wait for i1231-lift to print inactive (read only, the unit is not touched), start the 5 h
# cap clock, then the D 300 smoke, R_A, its bit check against A, trueres on s_A (with its x 1.001 control), and the gate.
# Any failure ends the segment with its own exit code; the gate writes `GATE n` to gate.txt (0 run R_seq, 10 run R_Ac and
# stop, 11 stop for t5). Run detached: systemd-run --user --unit=i1222c1 --collect bash seg1_1222c.sh
R=/home/nathan/Source/choptuik-large-d-raw/I1222-dh170
log() { echo "$(date -u '+%F %T UTC') $*" >> $R/seg1.log; }
until [ "$(systemctl --user is-active i1231-lift)" = inactive ]; do sleep 60; done
[ -s $R/cap_start.txt ] || date -u +%s > $R/cap_start.txt
log "i1231-lift inactive; cap clock $(cat $R/cap_start.txt)"
$R/smoke_1222c.sh; RC=$?; log "smoke rc $RC"; [ $RC = 0 ] || exit 20
T=$R/A_joint/release_ls_h15-23_D10000.0000_pc.npz
$R/run_1222c.sh R_A $T 5 1350 d5b4b553 0 -1 0 3000; RC=$?; log "R_A rc $RC"; [ $RC = 0 ] || exit 21
python3 $R/check_1222c.py --raw=$R --c0 >> $R/seg1.log 2>&1; RC=$?; log "C0 rc $RC"; [ $RC = 0 ] || exit 12
$R/trueres_1222c.sh 1500 "A=R_A/step_final.npz" f210,c130; RC=$?; log "trueres A rc $RC"; [ $RC = 0 ] || exit 22
$R/trueres_1222c.sh 800 "Actl=R_A/step_final.npz@1.001"; RC=$?; log "trueres Actl rc $RC"; [ $RC = 0 ] || exit 23
python3 $R/check_1222c.py --raw=$R --gate > $R/gate.out 2>&1; RC=$?
echo "GATE $RC" > $R/gate.txt; log "gate $RC"; cat $R/gate.out >> $R/seg1.log
exit 0
