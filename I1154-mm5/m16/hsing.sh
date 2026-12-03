#!/bin/bash
# #1154 (d) option (1) on mm5, one slot, 30 min in all: ho_sing.py at M 16, D 1000, xi1 0.10, from the ladder start.
# A: eta 0.075 with J's singular values; B: eta 0.15; C: eta 0.075 with arc chords 0.0375.
{
W=$HOME/Source/choptuik-i1154; O=$HOME/Source/choptuik-large-d-raw/I1154-mm5/m16; PY=$HOME/venv-314/bin/python
git -C $W fetch -q origin wip/i1154-xi && git -C $W checkout -q --detach 0fd94d30 || exit 2
cd $W/hp/trackb2 || exit 2
st=$O/start_M16_D1000.json
run() {  # name, cap in s, arguments
  n=$1; cap=$2; shift 2
  { echo "$(date -u '+%F %H:%M') start; ho_sing.py at $(git -C $W rev-parse --short=8 HEAD); cap $cap s";
    nice -n 10 timeout $cap $PY -u ho_sing.py --start=$st "$@" --out=$O/hs_$n.json;
    echo "exit $?"; echo "$(date -u '+%F %H:%M') end"; } > $O/hs_$n.log 2>&1
}
run A 660 --eta=0.075 --svd=1 --diag_from=3.0
run B 300 --eta=0.15 --diag_from=3.0
run C 780 --eta=0.075 --arc_eta=0.0375 --diag_from=3.159
exit 0
}
