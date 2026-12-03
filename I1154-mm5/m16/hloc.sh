#!/bin/bash
# #1154 (d) option (1) on mm5, one slot: the nearest singularity of the M 16 solution at each converged point past |x| 2
# (path_diag.py --locate=40), path step 0.075, to see whether one approaches the arc where the Newton start degrades.
{
W=$HOME/Source/choptuik-i1154; O=$HOME/Source/choptuik-large-d-raw/I1154-mm5/m16; PY=$HOME/venv-314/bin/python
cd $W/hp/trackb2 || exit 2
{ echo "$(date -u '+%F %H:%M') start; path_diag.py at $(git -C $W rev-parse --short=8 HEAD); cap 420 s";
  nice -n 10 timeout 420 $PY -u path_diag.py --start=$O/start_M16_D1000.json --xi1=0.10 --tp=1 --eta=0.075 --locate=40;
  echo "exit $?"; echo "$(date -u '+%F %H:%M') end"; } > $O/locate_M16_eta075.log 2>&1
exit 0
}
