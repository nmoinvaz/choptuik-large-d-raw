#!/bin/bash
# #1153 on dh610: the M 320 march on the re-noded chart, continued below D 3.024 (march_rn.py skips finished D and stops
# at the first D that fails, writing march_stopped.txt). The folder is pushed every 3 h while it runs and once at the end.
{
LIVE=/home/nathan/Source/choptuik-large-d-raw
O=$LIVE/I1153-dh610/march
W=/home/nathan/Source/i1153-march3
cd /home/nathan/Source/choptuik-1153-renode/hp || exit 1
( while sleep 10800; do timeout 900 bash $W/push_far.sh $LIVE I1153-dh610/march "I1153-dh610: M 320 march below D 3.024 (periodic push)" >> $W/push.log 2>&1; done ) &
P=$!
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC march3 start, rev $(git rev-parse --short=8 HEAD)" >> $O/i1153mq3.out
timeout 70h nice -n 10 /home/nathan/Source/venv-1153/bin/python3 -u i1153/march_rn.py $O \
  $LIVE/I1153-dh610/renode/rnpr_D3.0310_M320.npz $LIVE/I1153-dh610/pilot/p5y_D3.0300_M320.npz $LIVE/I1153-dh610/pilot/p5x_D3.0325_M320.npz \
  3.028 3.026 3.024 3.022 3.020 3.018 3.016 3.014 3.012 3.010 3.008 3.006 3.005 3.004 3.003 3.002 \
  --tag mq --threads 10 --refs /home/nathan/Source/choptuik-large-d-raw-push >> $O/i1153mq3.out 2>&1
rc=$?
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC march3 rc $rc" >> $O/i1153mq3.out
echo $rc > $O/i1153mq3.rc
kill $P
timeout 900 bash $W/push_far.sh $LIVE I1153-dh610/march "I1153-dh610: M 320 march below D 3.024 ended (rc $rc)" >> $W/push.log 2>&1
exit 0
}
