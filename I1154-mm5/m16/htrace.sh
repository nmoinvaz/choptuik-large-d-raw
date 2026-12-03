#!/bin/bash
# #1154 (d) option (1) on mm5, one slot: the Newton of M 16's arc steps 20, 22 and 24 (eta 0.075) with a fresh Jacobian.
{
W=$HOME/Source/choptuik-i1154; O=$HOME/Source/choptuik-large-d-raw/I1154-mm5/m16; PY=$HOME/venv-314/bin/python
git -C $W fetch -q origin wip/i1154-xi && git -C $W checkout -q --detach 78879d43 || exit 2
cd $W/hp/trackb2 || exit 2
{ echo "$(date -u '+%F %H:%M') start; ho_sing.py at $(git -C $W rev-parse --short=8 HEAD); cap 600 s";
  nice -n 10 timeout 600 $PY -u ho_sing.py --start=$O/start_M16_D1000.json --eta=0.075 --diag_from=99 \
    --trace_steps=20,22,24 --out=$O/hs_T.json;
  echo "exit $?"; echo "$(date -u '+%F %H:%M') end"; } > $O/hs_T.log 2>&1
exit 0
}
