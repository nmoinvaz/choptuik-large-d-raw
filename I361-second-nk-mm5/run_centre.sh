#!/bin/sh
. /Users/nathan/Source/out-361nk2/env.sh
cd $W
date -u '+start %Y-%m-%d %H:%M:%S'
nice -n 10 $PY -u rescale_centre_361.py $OUT/in/I361-second-dh370/s2/centre_36_big.json 1 48 $OUT/centre48_pt.json
/usr/bin/time -l nice -n 10 $PY -u second_361_run.py centre $OUT/centre48_pt.json $OUT/centre48_ns.json --blk=90,41,40 --steps=3
echo "exit $?"
date -u '+end %Y-%m-%d %H:%M:%S'
