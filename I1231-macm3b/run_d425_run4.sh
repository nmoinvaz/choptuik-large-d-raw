#!/bin/bash
# #1231 run 4: D 4.25 M 128 resumed from its checkpoint, --it_max=25, one lift beside the two lanes, THREADS 2.
L=$HOME/Source/choptuik-large-d-raw-i1153; O=$L/I1231-macm3b
PY=$HOME/Source/venv-macm3-i1231b/bin/python; HP=$HOME/Source/choptuik-i1231m3b/hp
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd $HP
caffeinate -is perl -e 'alarm shift @ARGV; exec @ARGV' 21600 nice -n 10 $PY -u highm_check.py lift --M=128 \
  --start=$O/inputs/lift1231_D4.2500_M96.npz --threads=2 --tag=lift1231 --out=$O/out/lift_D4.25.jsonl --no_dtau_timing \
  --kc=80 --ks=200 --nodes=0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7 --it_max=25 >> $O/out/lift_D4.25.log 2>&1
echo "rc $?" > $O/run4.exit
cp -p $HP/data/lowD_states/lift1231_D4.2500_M128*.npz $O/states/ 2>/dev/null
until mkdir $O/.pushlock 2>/dev/null; do sleep 15; done
perl -e 'alarm shift @ARGV; exec @ARGV' 900 bash $O/tools/push_far.sh $L I1231-macm3b "I1231-macm3b: D 4.25 M 128 run 4" >> $O/push.log 2>&1
rmdir $O/.pushlock
