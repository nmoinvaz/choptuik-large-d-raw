#!/bin/bash
# one chain of the #1159 step-1 audit (from solver/proof/ of the worktree choptuik-oldtasks-1159 at 45bbf308):
#   run_audit.sh TAG [logged|plain] [extra detla_audit options...]
# the M = 1 box, its Krawczyk step and row 11 of the M = 3 covering from the stored ray.json. Env: OPENBLAS_CORETYPE as given.
OUT=/home/nathan/Source/choptuik-large-d-raw/I1159-dh370
PY=/home/nathan/Source/venv-i800/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
TAG=$1; MODE=$2; shift 2
cd /home/nathan/Source/choptuik-oldtasks-1159/solver/proof || exit 9
if [ "$MODE" = logged ]; then
    run() { local name=$1; shift; nice -n 10 $PY detla_audit.py --log=$OUT/${TAG}_$name "$@"; }
    A=("$@")
    wrap() { local name=$1; shift; nice -n 10 $PY detla_audit.py --log=$OUT/${TAG}_$name "${A[@]}" -- "$@"; }
else
    wrap() { local name=$1; shift; nice -n 10 $PY "$@"; }
fi
echo "$(date -u '+%F %T') $TAG start ($MODE, OPENBLAS_CORETYPE=${OPENBLAS_CORETYPE:-default})"
wrap box certify_M2.py box 1 --chart=data/A_M2_chart_M1.json --h=1e-6 --w=0 --out=$OUT/${TAG}_box.json --log=$OUT/${TAG}_box.certlog > $OUT/${TAG}_box.out 2>&1; echo "$TAG box exit $?"
wrap kr certify_M2.py krawczyk --box=$OUT/${TAG}_box.json --shrink --reference=thmA1 > $OUT/${TAG}_kr.out 2>&1; echo "$TAG krawczyk exit $?"
mkdir -p $OUT/${TAG}_runs && cp lemma6b1_runs_M3_cert/ray.json $OUT/${TAG}_runs/
P3=$($PY -c "import json; print(','.join(json.load(open('lemma6b1_runs_M3_cert/ray.json'))['x']))")
wrap row lemma6b1_cover_M.py row --M=3 --h=1.1e-9 --x=$P3 --j=11 --runsdir=$OUT/${TAG}_runs > $OUT/${TAG}_row.out 2>&1; echo "$TAG row 11 exit $?"
echo "$(date -u '+%F %T') $TAG end"
