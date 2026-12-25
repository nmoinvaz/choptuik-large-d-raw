#!/bin/bash
# the mutations on d40_new (M 32): parts of the run that each mutation must break
R=$HOME/out1328res; S=$HOME/w1328res/solver/rt/rt_shoot_check_hp.py; I=$HOME/in1328/in1328/d40_new.rts
for m in o1 o2 o3 o4; do
  nice -n 10 ~/venv/bin/python $S $I --mutate=$m --only=seg4,seg5,node4 --procs=1 --bar=1e-29 > $R/mut_$m.log 2>&1; echo "$m exit $?" >> $R/mut.status
done
nice -n 10 ~/venv/bin/python $S $I --mutate=end --ends=1 --only=centre,cone --procs=1 --bar=1e-29 > $R/mut_end.log 2>&1; echo "end exit $?" >> $R/mut.status
nice -n 10 ~/venv/bin/python $S $I --mutate=dconst --ends=1 --only=centre,seg4,seg5 --procs=1 --bar=1e-29 --vs=$R/d40_new.json > $R/mut_dconst.log 2>&1; echo "dconst exit $?" >> $R/mut.status
nice -n 10 ~/venv/bin/python $S $I --mutate=dconst --ends=1 --only=centre,seg4,seg5 --procs=1 --bar=1e-29 > $R/mut_dconst_novs.log 2>&1; echo "dconst_novs exit $?" >> $R/mut.status
