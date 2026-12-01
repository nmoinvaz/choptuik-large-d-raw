#!/bin/bash
# #1124: the bit rows on hp built against multidouble 5.4.0 (crates.io), after build_md54: HP_TEAM=1 then HP_TEAM=0,
# 4 threads (the bits do not depend on the thread count), D 1291 and D 6666, one-ulp control.
R=$HOME/Source/i1124
B=$R/raw/I1124-dh370/bits
while [ ! -e $R/raw/I1124-dh370/build_md54/exit.txt ]; do sleep 20; done
[ "$(cat $R/raw/I1124-dh370/build_md54/exit.txt)" = "exit 0" ] || { echo "build failed" > $B/md54_chain.txt; exit 2; }
ST="$R/state/D1291_jump_s.npz $R/state/D6666_jump_ks7300.npz"
HP_TEAM=1 $R/tools/run_bits.sh md54_team_small $R/site_md54 $B 4 od,qd,jac 1 $ST
HP_TEAM=0 $R/tools/run_bits.sh md54_team0_small $R/site_md54 $B 4 od,qd,jac 1 $ST
echo done > $B/md54_chain.txt
