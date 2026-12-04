#!/bin/bash
# usage: pert.sh   for each quick command, run under {numpy,flint} x {plain,perturbed}; outputs to pert/<mode>_<p>/<id>.{out,json...}
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
B=$(dirname $(readlink -f $0))/pert
export OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=0
declare -a CMDS=(
 "A1|b5_label.py --json=OUT.json"
 "A3|b5_jump.py --json=OUT.json"
 "A4|b5_jump.py --h8log=b8m_h8_K4_L73.89_d0_1e7.log --json=OUT.json"
 "B3|b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e7.json --json=OUT.json"
 "C2|b8m_bounds.py 4 73.89"
 "C3|b5_bounds.py --kappa=0.3 --Z=0.0085 --json=OUT.json"
 "C4|b8m_h8.py 4 73.89 --log=b8m_scan_K4_box.log --rA=2e-6 --rW=2e-6"
 "E1|entire_cert_rig.py planted"
 "E2|entire_cert_omega.py planted"
 "E3|entire_cert_omega.py real"
 "F1|route3_head.py --lemmas"
 "F3|route3_bound.py --lemmas"
 "F4|route3_head.py --scope"
)
for mode in numpy flint; do for p in 40; do
  d=$B/${mode}_$p; mkdir -p $d; cp -r $B/base40/solver $d/ 2>/dev/null
  cd $d/solver/proof
  for c in "${CMDS[@]}"; do
    id=${c%%|*}; args=${c#*|}; args=${args//OUT/$d/$id}
    DETLA_LA=$mode DETLA_LA_PERTURB_BALL=$p timeout 900 nice -n 10 $PY $args > $d/$id.out 2> $d/$id.err
    echo "$mode p=$p $id rc=$?" >> $B/summary40.txt
  done
done; done
echo done >> $B/summary40.txt
