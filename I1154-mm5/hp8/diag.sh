#!/bin/bash
# #1154 amendment 6 (c): hp8_diag.py at D $1 (M 8 kernel site_m8), one thread; $2 = 1 adds S0 in octo-double.
{
set -u
D=$1; OD=${2:-0}; R=$HOME/Source/i1154c; W=$HOME/Source/choptuik-i1154; O=$HOME/Source/choptuik-large-d-raw/I1154-mm5/hp8
PY=$HOME/venv-314/bin/python
case $D in 1000) ST=release_ls_h31_D1000.0000.npz ;; 4000) ST=release_ls_h23_D4000.0000.npz ;; *) exit 2 ;; esac
cd $W/hp/trackb2 || exit 2
{ echo "# hp8_diag.py at $(git -C $W rev-parse --short=8 HEAD), kernel site_m8 (6415a52e), $(date -u '+%F %H:%M') UTC";
  RAYON_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$R/site_m8:$R/site_md nice -n 10 $PY -u hp8_diag.py \
    --state=$R/inputs/$ST --steps=2 --S0_od=$OD --threads=1
  echo "exit $?"; echo "$(date -u '+%F %H:%M') end"; } > $O/diag_D$D.log 2>&1
exit 0
}
