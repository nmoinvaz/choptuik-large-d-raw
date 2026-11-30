#!/bin/bash
# #1129 slot 1 after jobLad4: jobT's two D 2e4 join starts for step 2 at D 2e4.
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/site1129b
ST=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/states
H=$ST/I1098-mm5_ladder_D20000_tail_h13_M48.npz
JS=/Users/nathan/Source/choptuik-1129/hp/join_start.py
R() { tag=$1; shift; echo "== $tag start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_step2.txt; (cd /Users/nathan/Source/choptuik-1129/hp && nice -n 10 $PY $JS "$@" --out=$OLDPWD/start/$tag.npz --threads=1) > start/$tag.log 2>&1; echo "== $tag rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_step2.txt; }
n=0; until grep -q "(jobLad4)" runs_i.txt || [ $n -ge 2880 ]; do sleep 15; n=$((n+1)); done
R D20000_zJ0.667 $H --kc=120 --ks=160 --ks2=120,240
R D20000_zJ0.5 $H --xJ=0.7071067811865476 --kc=120 --ks=160 --ks2=120,240
echo "== jobT done $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_step2.txt
exit
}
