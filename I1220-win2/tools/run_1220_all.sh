#!/bin/bash
# #1220: all cases in order, one at a time at 4 threads (BelowNormal through the launcher): D 206, P3, P2, then the controls C1 and C2 (the jump only)
{
R=C:/Users/nathan/Source/raw-pinned-i1177
B=/c/Users/nathan/Source/i1177-run/chain_start_1220.sh
bash $B D206.0 206.0 $R/T138-win2/chain_o/anm_pin3_D206.0000.npz 1 4
bash $B D216.13125 216.13125 $R/I461-win2/crawlB3/anm_pin3_D216.1312.npz 1 4
bash $B D228.13125 228.13125 $R/I603-win2/chain/anm_pin3_D228.1312.npz 1 4
bash $B C1_D206.0_from_D207 206.0 $R/T138-win2/chain_o/anm_pin3_D207.0000.npz 0 4
bash $B C2_D206.0_p_x1.01 206.0 C:/Users/nathan/Source/i1177-run/c2_1220/anm_pin3_D206.0000_c2.npz 0 4
exit 0
}
