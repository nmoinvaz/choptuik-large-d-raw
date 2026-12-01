#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P
export PYTHONPATH=$S/site1129b
PY=/Users/nathan/venv-314/bin/python
one() {
  tag=$1; shift
  echo "== $tag start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_step.txt
  timeout 3600 nice -n 15 $PY a1_step.py e1 "$@" --json=step/$tag.json > step/$tag.log 2>&1
  echo "== $tag rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_step.txt
}
one e1lin_D1000 fam_D1000_a2_b1302.npz $S/states/D1000.npz --lin=1
one e1lin_D1000_mut fam_D1000_a2_b1302.npz $S/states/D1000.npz --lin=1 --mutate=eq
one e1lin_D250 fam_D250_a2_b641.npz $S/states/D250.npz --lin=1
echo "== jobS2 done $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_step.txt
exit
}
