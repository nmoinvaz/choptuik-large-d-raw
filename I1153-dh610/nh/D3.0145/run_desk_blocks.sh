#!/bin/bash
# #1153 D 3.0145 desk work (t5, 10 Dec 14:27 UTC): the residual by block at the 3.0145 and 3.0150 build starts. No Newton call.
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.0145/desk
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
for s in "nh3145s_D3.0145_M320 $R/D3.0145/nh3145s_D3.0145_M320.npz" "nh3150s_D3.0150_M320 $R/D3.015/nh3150s_D3.0150_M320.npz"; do
  set -- $s
  nice -n 10 $HOME/Source/venv-1153/bin/python3 -u i1153/jac_diag.py $2 $O --blocks_only --tag db_$1 --threads 8 > $O/db_$1.out 2>&1 &
done
wait
