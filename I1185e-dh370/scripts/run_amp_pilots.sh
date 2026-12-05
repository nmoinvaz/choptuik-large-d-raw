#!/bin/bash
# run_amp_pilots.sh: amp_flint_par.py at the node's arguments (wf 0.99, J 1000, 960 bits, --fit phys --mf 6:12) cut at K 15:
# pilot A with 2 procs (the stored node's), pilot B with 6, each into the raw run worktree, with the log and /usr/bin/time -v
O=~/Source/raw-run-1185e/I1185e-dh370/amp_pilot; T=~/Source/choptuik-1185e-run/solver/inner_amp; PY=~/Source/venv-1169/bin/python
cd $T || exit 2
for p in 2 6; do
  date -u '+%F %T start procs '$p >> $O/pilots.txt
  /usr/bin/time -v -o $O/pilot_K15_procs$p.time nice -n 10 $PY amp_flint_par.py 0.99 15 1000 960 --procs $p --fit phys --mf 6:12 --out $O/pilot_K15_procs$p.json > $O/pilot_K15_procs$p.log 2>&1
  echo "exit $? " $(date -u '+%F %T') >> $O/pilots.txt
done
echo done >> $O/pilots.txt
