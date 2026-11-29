#!/bin/bash
# #1117 job wrapper on mm5: the fastmul7 kernel (~/Source/fastmul7-site) with the Python folder HPDIR, nice 10, a time cap
#     nkjob_mm5.sh HPDIR CAP LOG cmd args...   (run in its own hc terminal)
{
HPDIR=$1; CAP=$2; LOG=$3; shift 3
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
export PYTHONPATH=/Users/nathan/Source/fastmul7-site
cd $HPDIR || exit 1
date -u "+start %Y-%m-%d %H:%M:%S UTC" >> $LOG
echo "cmd ($HPDIR): $*" >> $LOG
nice -n 10 timeout $CAP /Users/nathan/venv-314/bin/python -u "$@" >> $LOG 2>&1
rc=$?
date -u "+end %Y-%m-%d %H:%M:%S UTC rc $rc" >> $LOG
exit $rc
}
