#!/usr/bin/env bash
# steps of the CAPD covering of Theorem A(7) on dh370 (#360): i360.sh pilot | mut | cover RATE | box
set -euo pipefail
export CMAKE_PREFIX_PATH=$HOME/capd_i360/prefix/usr CPATH=$HOME/capd_i360/prefix/usr/include LIBRARY_PATH=$HOME/capd_i360/prefix/usr/lib64 PY=$HOME/Source/venv-1274m/bin/python CAPD_FLOW=$HOME/capd_i360/bin/capd_flow
R=$HOME/capd_i360/raw; COVER=$R/I360-win2/m7_cert015/cover/lemma6b1_runs_M7_cert015; BOX=$R/I360-win2/m7_cert015/kit/data/A_M2_box_M7_fallback.json; KIT=$R/I360-mac-capd/kit
cd ~/Source/choptuik-i360-capd/solver/proof/capd_flow
[ "$(git rev-parse --short=8 HEAD)" = b0d88cfc ] || { echo "wrong commit"; exit 1; }
case $1 in
  pilot) JOBS=9 ./pilot.sh ~/capd_i360 $COVER $KIT/pilot_mac.log ;;
  mut) $PY run_full.py run $COVER $BOX $KIT/box ~/capd_i360/out_mut --rows=0-0 --parts=cover --mutate=stored ;;
  cover) grep -q 'PILOT: PASS' ~/capd_i360/pilot_run.log || { echo "no passing pilot"; exit 1; }
    exec $PY run_full.py run $COVER $BOX $KIT/box ~/capd_i360/out_cover --parts=controls,cover --procs=9 --rate=$2 ;;
  box) grep -q 'PILOT: PASS' ~/capd_i360/pilot_run.log || { echo "no passing pilot"; exit 1; }
    exec $PY run_full.py run $COVER $BOX $KIT/box_1e-28 ~/capd_i360/out_box --parts=controls,box --point=num=mp,prec=192,order=60,tol=1e-52 --c1=num=mp,prec=128,order=35,tol=1e-30 ;;
esac
