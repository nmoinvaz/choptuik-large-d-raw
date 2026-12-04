#!/bin/bash
# usage: chains.sh TREE_ROOT LABEL [MODE]   runs each chain from TREE_ROOT/solver/proof, chains in parallel, logs in ./out_LABEL
T=$1; L=$2; MODE=${3:-}
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
OUT=$(dirname $(readlink -f $0))/out_$L; mkdir -p $OUT
cd $T/solver/proof
export OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=0
[ -n "$MODE" ] && export DETLA_LA=$MODE
run() { # chain name, then command words
  local c=$1 n=$2; shift 2
  local t0=$(date +%s)
  timeout 3000 nice -n 10 $PY "$@" > $OUT/$c.$n.out 2> $OUT/$c.$n.err
  echo "$c.$n rc=$? t=$(( $(date +%s) - t0 ))s :: $*" >> $OUT/summary.txt
}
chainA() { run A 1 b5_label.py --json=b5_label.json; run A 2 b5_label.py check; run A 3 b5_jump.py --json=b5_jump.json
           run A 4 b5_jump.py --h8log=b8m_h8_K4_L73.89_d0_1e7.log --json=b5_jump_d0_1e7.json
           run A 5 b5_jump.py --h8log=b8m_h8_K4_L73.89_d0_1e6.log --json=b5_jump_d0_1e6.json; }
chainB() { run B 1 b7_adjoint.py point --out=b7_box_point.json; run B 2 b7_adjoint.py adjoint --box=b7_box_point.json --out=b7_adjoint_point.json
           run B 3 b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e7.json --json=b7_ift.json
           run B 4 b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e6.json
           run B 5 b7_ift.py --adj=b7_adjoint.json --jump=b5_jump.json; }
chainC() { run C 1 b8_bounds.py 4 73.89; run C 2 b8m_bounds.py 4 73.89; run C 3 b5_bounds.py --kappa=0.3 --Z=0.0085 --json=b5_bounds_k0.3_Z0.0085.json
           run C 4 b8m_h8.py 4 73.89 --log=b8m_scan_K4_box.log --rA=2e-6 --rW=2e-6; }
chainD() { run D 1 b8m_lc.py 4 73.89 --rA=2e-6 --rW=2e-6 --lip; }
chainE() { run E 1 entire_cert_rig.py planted; run E 2 entire_cert_omega.py planted; run E 3 entire_cert_omega.py real; }
chainF() { run F 1 route3_head.py --lemmas; run F 2 route3_head.py --check; run F 3 route3_bound.py --lemmas; run F 4 route3_head.py --scope; }
chainG() { run G 1 route3_bound.py --constants; run G 2 route3_bound.py --check; }
for ch in ${CHAINS:-A B C D E F G}; do chain$ch & done
wait
echo done >> $OUT/summary.txt
