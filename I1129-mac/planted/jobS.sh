#!/bin/bash
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
MOB=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/mob1129
ST=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/states
S2=$ST/I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz
R() { tag=$1; shift; echo "== $tag start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; nice -n 10 $PY ampl.py run "$@" $tag.npz --hmob=8 > $tag.log 2>&1; echo "== $tag rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; }
if [ "$1" = A ]; then
  R ampl_D2000_a8_b326_K1300 $S2 $MOB 1300 326
else
  n=0; until grep -q "jobI done" runs_i.txt || [ $n -ge 720 ]; do sleep 10; n=$((n+1)); done
  R ampl_D1000_a8_b326_K700 D1000_kc240_xl_fm0.npz $MOB 700 326
  R ampl_D2000_a8_b213_K1300 $S2 $MOB 1300 213
fi
echo "== jobS $1 done $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt
exit
}
