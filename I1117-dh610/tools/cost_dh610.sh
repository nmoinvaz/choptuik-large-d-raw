#!/bin/bash
# #1117: after i1117-crit8, the products' seconds interleaved under one load (form_s_nk.py cost), site_nk, 2 threads
{
W=/home/nathan/Source/choptuik-large-d-1088a
H=/home/nathan/Source/choptuik-i1117/hp
R=/home/nathan/Source/raw-i1117/I1117-dh610
while systemctl --user is-active --quiet i1117-crit8; do sleep 30; done
echo "$(date -u '+%Y-%m-%d %H:%M:%S') free -g available $(free -g | awk '/^Mem:/{print $7}') GB" >> $R/cost/cost.log
bash $H/nkjob2.sh $W/site_nk $H 30m $R/cost/cost.log form_s_nk.py cost $R/inputs/D1291_jump_s_D1291.0000.npz $R/cost \
  --harm 5 --threads 2 --rounds 3
exit
}
