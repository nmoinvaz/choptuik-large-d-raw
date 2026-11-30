#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P
export PYTHONPATH=$S/site1129b
n=0; until grep -q "^(jobN)" runs_i.txt || [ $n -ge 720 ]; do sleep 10; n=$((n+1)); done
r() { local tag=$1; shift; echo "== $tag start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt
  nice -n 10 /Users/nathan/venv-314/bin/python null_harm.py "$@" > $tag.log 2>&1
  echo "== $tag rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; }
r null_harm_D1000_zJ0.5 run step2/D1000_zJ0.5_kc240_ctl.npz null_harm_D1000_zJ0.5.npz --json=null_harm_D1000_zJ0.5.json
echo "(jobN2)" >> runs_i.txt
exit
}
