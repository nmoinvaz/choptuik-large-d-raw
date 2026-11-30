#!/bin/bash
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
MOB=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/mob1129
ST=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/states
S2=$ST/I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz
R() { tag=$1; shift; echo "== $tag start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; nice -n 10 $PY ampl.py run "${@:1:4}" $tag.npz "${@:5}" > $tag.log 2>&1; echo "== $tag rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; }
n=0; until grep -q "jobT done" runs_step2.txt || [ $n -ge 1440 ]; do sleep 15; n=$((n+1)); done
R ampl_D2000_a4_b213_K1350 $S2 $MOB 1350 213 --hmob=4
echo "== jobA4b done $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt
exit
}
