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
  timeout 10800 nice -n 15 $PY a1_step.py run "$@" --json=step/$tag.json > step/$tag.log 2>&1
  echo "== $tag rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_step.txt
}
one b0_D1000_a2 fam_D1000_a2_b1302.npz $S/states/D1000.npz --lin=1 --b0=1
one b0_D1000_a2_seed fam_D1000_a2_b1302.npz $S/states/D1000.npz --lin=1 --b0=1 --mutate=seed
echo "== jobS4a done $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_step.txt
exit
}
