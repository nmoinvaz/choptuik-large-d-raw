#!/bin/bash
R=$HOME/Source/i1124
B=$R/raw/I1124-dh370/bits
ST="$R/state/D1291_jump_s.npz $R/state/D6666_jump_ks7300.npz"
HP_TEAM=1 $R/tools/run_bits.sh team_small $R/site_team $B 8 od,qd,jac 1 $ST
HP_TEAM=0 $R/tools/run_bits.sh team0_small $R/site_team $B 8 od,qd,jac 1 $ST
