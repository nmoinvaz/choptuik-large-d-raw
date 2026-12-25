source ~/Source/out-1326n9/env.sh; cd $C
date -u; nice -n 10 $P weak2.py check $R/plant; echo rc=$?; date -u; nice -n 10 $P weak2.py check $R/plant --mutate=noouter; echo rc=$?; date -u; echo DONE
