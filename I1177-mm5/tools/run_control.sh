#!/bin/bash
# #1087's control on mm5: hp/i1087/held_control.py run, arm ARM, into I1087-mm5/OUTSUB (log OUTSUB/run_ARM.log)
#     run_control.sh ARM THREADS OUTSUB [DS] [extra options]
{
ARM=$1; T=$2; SUB=$3; DS=${4:-}; shift 4 2>/dev/null
R=$HOME/Source/raw-i1087/I1087-mm5
HP=$HOME/Source/choptuik-1087/hp
mkdir -p $R/$SUB
cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$HOME/Source/fastmul7-site
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC arm $ARM threads $T held_control.py $(git hash-object i1087/held_control.py) HP $(git rev-parse --short=8 HEAD)" >> $R/$SUB/run_$ARM.log
nice -n 10 timeout 12h $HOME/venv-314/bin/python -u i1087/held_control.py run $R/$SUB --chain $R/inputs/chain_anm_pin3_D263.5987.npz \
  --arm $ARM --threads $T ${DS:+--Ds $DS} "$@" >> $R/$SUB/run_$ARM.log 2>&1
echo "job rc $? $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $R/$SUB/run_$ARM.log
exit
}
