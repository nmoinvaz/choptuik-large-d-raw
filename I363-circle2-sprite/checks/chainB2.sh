#!/bin/bash
D=~/raw363/I363-circle2-sprite/R12K16
~/out363g/checks/chainr.sh 14 15 seedray
grep -q "ARC DONE" $D/sector_14_rev_*.log || { echo "chain B stopped at sector 14" >> $D/chain_status.log; exit 1; }
~/out363g/checks/chainr.sh 13 14
