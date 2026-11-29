#!/bin/bash
# #1117 job wrapper on dh610 with a chosen kernel site: nice 10, a time cap
#     nkjob2.sh SITE HPDIR CAP LOG cmd args...   (run under systemd-run --user, CPUQuota 200%)
{
SITE=$1; HPDIR=$2; CAP=$3; LOG=$4; shift 4
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE
cd $HPDIR || exit 1
date -u "+start %Y-%m-%d %H:%M:%S UTC" >> $LOG
echo "cmd ($SITE, $HPDIR): $*" >> $LOG
nice -n 10 timeout $CAP /home/nathan/Source/venv-i1058/bin/python -u "$@" >> $LOG 2>&1
rc=$?
date -u "+end %Y-%m-%d %H:%M:%S UTC rc $rc" >> $LOG
exit $rc
}
