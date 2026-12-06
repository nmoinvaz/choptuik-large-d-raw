#!/bin/bash
# S (the settled run) then K (the 5-product control with the h13 preconditioner), one after the other
R=/home/nathan/Source/choptuik-large-d-raw/I1222-dh170
TMO=9000 bash $R/run_1222b.sh S_settled $R/A_joint/release_ls_h15-23_D10000.0000_pc.npz 60 5400 15 5900 d5b4b553
echo "chain_1222b: S ended $(date -u '+%H:%M:%S UTC')"
TMO=3000 bash $R/run_1222b.sh K_h13pc auto 5 0 0 1350 35ca1dc3
echo "chain_1222b: K ended $(date -u '+%H:%M:%S UTC')"
