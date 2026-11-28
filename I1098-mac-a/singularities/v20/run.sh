#!/bin/bash
# #1098 (coordinator, 2026-11-28): closed_form.py, algebraic.py and delta_singularities.py on the 20-point ladder
# (records at raw 264270edd, the fit of record 1.643893745125357513722869 +- 5.9e-24, I1098-mac-a/fit20), each with its
# planted and random controls; run from main's hp/ (delta_singularities.py imports ladder_fit.py).
{
R=$HOME/Source/choptuik-large-d-raw-1088a/I1098-mac-a
PY=$HOME/venv-314/bin/python
V=1.643893745125357513722869; B=5.9e-24
F=$(ls -d $R/ladder_records/D* | sort -t D -k2 -n | tr '\n' ' ')
# the closed-form searches ran first (closed_form/v20/run.log); this rerun is the singularity part only
cd $HOME/Source/choptuik-large-d/hp; export PYTHONPATH=$HOME/Source/choptuik-large-d/hp
S=$R/singularities
nice -n 10 $PY -u $S/delta_singularities.py real $F > $S/v20/real.log 2>&1; echo "sing real rc $?" >> $S/v20/run.log
nice -n 10 $PY -u $S/delta_singularities.py real $F --taylor=6 > $S/v20/taylor_real.log 2>&1; echo "sing taylor rc $?" >> $S/v20/run.log
for t in T1 T2 T3; do
  nice -n 10 $PY -u $S/delta_singularities.py planted $F --truth=$t --seed=1 > $S/v20/planted_$t.log 2>&1; echo "sing planted $t rc $?" >> $S/v20/run.log
done
echo "done $(date -u +%H:%M:%S)" >> $S/v20/run.log
exit
}
