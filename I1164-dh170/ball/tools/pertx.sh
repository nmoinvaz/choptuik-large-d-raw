#!/bin/bash
# usage: pertx.sh ID P MODE...   one command under the planted ball shift P (0 = none), written to pert/x_<MODE>_<P>/<ID>.{out,err}
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
B=$(dirname $(readlink -f $0))/pert
export OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=0
id=$1; p=$2; shift 2
for mode in "$@"; do
  d=$B/x_${mode}_$p; mkdir -p $d; [ -d $d/solver ] || cp -r $B/base40/solver $d/
  cd $d/solver/proof
  case $id in
    B1) args="b7_adjoint.py point --out=$d/B1.json";;
    B2) args="b7_adjoint.py adjoint --box=b7_box_point.json --out=$d/B2.json";;
    D1) args="b8m_lc.py 4 73.89 --rA=2e-6 --rW=2e-6 --lip";;
    G1) args="route3_bound.py --constants";;
    H1) args="family_amps.py";;
  esac
  t0=$(date +%s)
  DETLA_LA=$mode DETLA_LA_PERTURB_BALL=$p timeout 2400 nice -n 10 $PY $args > $d/$id.out 2> $d/$id.err
  echo "$mode p=$p $id rc=$? t=$(( $(date +%s) - t0 ))s" >> $B/summaryx.txt
done
