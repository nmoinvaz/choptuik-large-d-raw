#!/bin/bash
# D 4.25 after the M 128 chain has ended (its first start failed on the missing pass-1 record, see README)
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3d
while pgrep -f chain_m128.sh >/dev/null; do sleep 20; done
mv $O/logs/D4.25.log $O/logs/D4.25_try1_nopoints.log; rm -f $O/logs/D4.25.exit
$O/tools/m128_point.sh 4.25 300 500 4 > $O/logs/chain_m128_4.25b.out 2>&1
