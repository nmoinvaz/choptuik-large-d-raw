#!/bin/bash
D=~/raw363/I363-circle2-sprite/R12K16
~/out363g/checks/chain.sh 10 9
grep -q "ARC DONE" $D/sector_10_chain*.log || { echo "chain A stopped at sector 10" >> $D/chain_status.log; exit 1; }
~/out363g/checks/chain.sh 11 10
grep -q "ARC DONE" $D/sector_11_chain*.log || { echo "chain A stopped at sector 11" >> $D/chain_status.log; exit 1; }
~/out363g/checks/chain.sh 12 11
