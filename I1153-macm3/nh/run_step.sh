#!/bin/bash
# usage: run_step.sh TAG(3.0200|3.0180) STATEFILE [control]
cd ~/Source/choptuik-large-d-raw-i1153/I1153-macm3/nh
source ~/Source/venv-macm3-i1153b/bin/activate
H=~/Source/choptuik-i1153m3c/hp/i1153
D=$1; ST=in/$2
P="nice -n 10 caffeinate -is python -I"
$P $H/node_half.py $ST nhs_D${D}_M320.npz --threads 6 > node_half_D$D.log 2>&1
echo "node_half exit $? $(date -u '+%H:%M UTC')" >> steps_D$D.log
if [ "$3" = control ]; then
  $P $H/node_half.py $ST ctl_shift_D$D.npz --threads 6 --mutate shift > ctl_shift_D$D.log 2>&1
  echo "control shift exit $? (must be 1) $(date -u '+%H:%M UTC')" >> steps_D$D.log
fi
$P $H/pilot.py nhs_D${D}_M320.npz . --tag nh --threads 6 > pilot_D$D.log 2>&1
echo "pilot exit $? $(date -u '+%H:%M UTC')" >> steps_D$D.log
echo done >> steps_D$D.log
