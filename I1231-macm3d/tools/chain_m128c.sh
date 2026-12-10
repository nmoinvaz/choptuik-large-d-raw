#!/bin/bash
# D 5.75 after D 4.25 (its first start failed on the missing pass-1 record, see README)
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3d
while pgrep -f chain_m128b.sh >/dev/null; do sleep 20; done
$O/tools/m128_point.sh 5.75 400 600 4 > $O/logs/chain_m128_5.75b.out 2>&1
