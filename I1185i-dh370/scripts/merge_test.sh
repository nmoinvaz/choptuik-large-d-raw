#!/bin/bash
# merge_test.sh: the audit pilot and the table rebuild on the branch merged with origin/main (af804d39), whether the committed tables reproduce
W=~/Source/i1185p-dh370-work
bash $W/scripts/run_pilot_mg.sh $W/pilot_mg
bash $W/scripts/rebuild2.sh ~/Source/choptuik-1185p-mg ~/Source/i1177f-dh370-work/runs $W/pilot_mg/pilot_a.json $W/rb_mg > $W/rb_mg.log 2>&1
echo done > $W/rb_mg.done
