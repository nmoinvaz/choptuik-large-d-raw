#!/bin/bash
# run_subset.sh COMMIT WORK RAW [ENV=VAL ...]: the CI subset, as bits.yml runs it, on this machine
export PYTHONUTF8=1
PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
COMMIT=$1; WORK=$2; RAW=$3; shift 3
for kv in "$@"; do export "$kv"; done
ONLY=m1_c1,ci_cover_ray,ci_cover_row11,ci_structure_M5,ci_structure_M5_chart,ci_plan_M5
cd /d/choptuik-i1167 || exit 1
t0=$(date +%s)
$PY solver/proof/step5_run.py 1,4 --commit=$COMMIT --work=$WORK --raw=$RAW --py=$PY --jobs=3 --only=$ONLY
echo "step5_run exit $? after $(( $(date +%s)-t0 )) s"
