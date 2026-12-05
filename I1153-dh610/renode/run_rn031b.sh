#!/bin/bash
# restart of run_rn031.sh at 10 threads: resumes from the checkpoint after call 1 (threads are not in the start fingerprint)
# the re-noded D 3.031 state (renode.py) solved at M 320: Newton calls under the M 320 track's stop rules, then the replan
source ~/Source/venv-1153/bin/activate
cd ~/Source/choptuik-1153-renode/hp
R=~/Source/choptuik-large-d-raw/I1153-dh610/renode
nice -n 10 python3 i1153/pilot.py $R/rn_D3.0310_M320.npz $R --it_max 8 --tag rnp --threads 10 --min_cut 2 --gate_calls 3 --gate_F 1e-3 >> $R/i1153rn-d3031-m320.out 2>&1
rc=$?
echo $rc > $R/i1153rn-d3031-m320.rc
[ $rc -eq 0 ] || exit $rc
nice -n 10 python3 i1153/pilot.py $R/rnp_D3.0310_M320.npz $R --replan --tag rnpr --threads 10 > $R/i1153rn-d3031-m320-replan.out 2>&1
echo $? > $R/i1153rn-d3031-m320-replan.rc
