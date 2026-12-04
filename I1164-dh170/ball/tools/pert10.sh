#!/bin/bash
# usage: pert.sh   for each quick command, run under {numpy,flint} x {plain,perturbed}; outputs to pert/<mode>_<p>/<id>.{out,json...}
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
B=$(dirname $(readlink -f $0))/pert
export OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=0
declare -a CMDS=(
 "C2|b8m_bounds.py 4 73.89"
 "E1|entire_cert_rig.py planted"
 "E2|entire_cert_omega.py planted"
 "E3|entire_cert_omega.py real"
 "F1|route3_head.py --lemmas"
 "F3|route3_bound.py --lemmas"
 "F4|route3_head.py --scope"
)
for mode in numpy flint; do for p in 10; do
  d=$B/${mode}_$p; mkdir -p $d; cp -r $B/base40/solver $d/ 2>/dev/null
  cd $d/solver/proof
  for c in "${CMDS[@]}"; do
    id=${c%%|*}; args=${c#*|}; args=${args//OUT/$d/$id}
    DETLA_LA=$mode DETLA_LA_PERTURB_BALL=$p timeout 900 nice -n 10 $PY $args > $d/$id.out 2> $d/$id.err
    echo "$mode p=$p $id rc=$?" >> $B/summary10.txt
  done
done; done
echo done >> $B/summary10.txt
