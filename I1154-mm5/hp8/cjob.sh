#!/bin/bash
# #1154 amendment 6 (c): hp8_delta.py run at D $1 on the ladder state, with the M 8 build (site_m8, 6415a52e), one thread.
{
set -u
D=$1; R=$HOME/Source/i1154c; W=$HOME/Source/choptuik-i1154; O=$HOME/Source/choptuik-large-d-raw/I1154-mm5/hp8
PY=$HOME/venv-314/bin/python
case $D in 1000) ST=release_ls_h31_D1000.0000.npz ;; 4000) ST=release_ls_h23_D4000.0000.npz ;; *) exit 2 ;; esac
cd $W/hp/trackb2 || exit 2
{ echo "# hp8_delta.py at $(git -C $W rev-parse --short=8 HEAD), kernel site_m8 (6415a52e), $(date -u '+%F %H:%M') UTC, host $(hostname -s)";
  RAYON_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$R/site_m8:$R/site_md nice -n 10 $PY -u hp8_delta.py run \
    --state=$R/inputs/$ST --record=$R/inputs/direct_s_D$D.jsonl --b2=$O/../nested/b2n_D$D.json --out=$O/hp8_D$D.json \
    --threads=1 --it_max=12 --cap_h=2
  echo "exit $?"; echo "$(date -u '+%F %H:%M') end"; } > $O/hp8_D$D.log 2>&1
exit 0
}
