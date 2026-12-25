#!/bin/bash
# the controls on d40_new and d40_old with the final script (parts of the run that each control must break)
R=$HOME/out1328res; S=$HOME/w1328res/solver/rt/rt_shoot_check_hp.py; I=$HOME/in1328/in1328
run() { name=$1; shift; nice -n 10 ~/venv/bin/python $S "$@" > $R/ctl_$name.log 2>&1; echo "$name exit $?" >> $R/ctl.status; }
for m in o1 o2 o3 o4; do run $m $I/d40_new.rts --mutate=$m --only=seg4,seg5,node4 --procs=2; done
run end $I/d40_new.rts --mutate=end --ends=1 --only=centre,cone --procs=2
run dconst $I/d40_new.rts --mutate=dconst --only=seg4,seg5,seg6,seg7 --procs=2
run dconst_vs $I/d40_new.rts --mutate=dconst --ends=1 --only=centre,seg4,seg5 --procs=2 --fbar=1 --vs=$R/d40_new.json
run dconst_nofbar $I/d40_new.rts --mutate=dconst --only=seg4,seg5,seg6,seg7 --procs=2 --fbar=1
run old_plain $I/d40_old.rts --only=seg4,seg5,seg6,seg7 --procs=2
run new_plain $I/d40_new.rts --only=seg4,seg5,seg6,seg7 --procs=2
nice -n 10 ~/venv/bin/python $S --compare_eqs=1 > $R/ctl_compare.log 2>&1; echo "compare exit $?" >> $R/ctl.status
