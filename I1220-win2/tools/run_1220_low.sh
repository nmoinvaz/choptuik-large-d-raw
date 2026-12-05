#!/bin/bash
# #1220, beyond the order (exploratory, not in the rule): the jump and gate from the stored chain states at D 180.0, 150.0 and 100.0, 4 threads, one at a time
{
R=C:/Users/nathan/Source/raw-pinned-i1177
B=/c/Users/nathan/Source/i1177-run/chain_start_1220.sh
bash $B X_D180.0 180.0 $R/T138-win2/chain_o/anm_pin3_D180.0000.npz 1 4
bash $B X_D150.0 150.0 $R/T138-win2/chain/anm_pin3_D150.0000.npz 1 4
bash $B X_D100.0 100.0 $R/T138-win2/chain/anm_pin3_D100.0000.npz 1 4
exit 0
}
