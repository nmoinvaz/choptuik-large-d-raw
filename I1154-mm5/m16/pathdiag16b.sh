#!/bin/bash
# #1154 (d): where B2's path fails at M 16 (path_diag.py, Taylor-series starts, eta 0.075), D 1000, xi1 0.10, the ladder start.
{
W=$HOME/Source/choptuik-i1154; O=$HOME/Source/choptuik-large-d-raw/I1154-mm5/m16; PY=$HOME/venv-314/bin/python
git -C $W checkout -q --detach 8c70c59b || exit 2
cd $W/hp/trackb2 || exit 2
{ echo "$(date -u '+%F %H:%M') start; path_diag.py at $(git -C $W rev-parse --short=8 HEAD)";
  nice -n 10 $PY -u path_diag.py --start=$O/start_M16_D1000.json --xi1=0.10 --tp=1 --eta=0.075;
  echo "exit $?"; echo "$(date -u '+%F %H:%M') end"; } > $O/path_M16_eta075.log 2>&1
exit 0
}
