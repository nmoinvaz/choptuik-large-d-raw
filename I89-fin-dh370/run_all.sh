#!/bin/bash
cd /home/nathan/Source/choptuik-89fin/solver/inner_conv
R=/home/nathan/Source/out-89fin/raw; L=$R/I361-box-lower-macm3; PY=/home/nathan/Source/venv-1326m/bin/python
B="$R/I361-box-second-macm3/centre.json.gz:$L/box_r0:4,$L/centre_r1.json.gz:$L/box_r1:7,$L/centre_r2b.json.gz:$L/box_r2b:17,$L/centre_r3b.json.gz:$L/box_r3b:4"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
run() { echo "## $*"; nice -n 19 "$@" 2>&1 | tail -${TAILN:-3}; echo "exit ${PIPESTATUS[0]}"; }
run $PY shift_guard_89.py
run $PY shift_guard_89.py --mutate=noguard
run $PY c_change_89.py --selftest
for m in noyc noloop noexp now small; do run $PY c_change_89.py --selftest --mutate=$m; done
run $PY nk_box_second_point.py --selftest
for m in nod r09 c05 nodb rmin now; do run $PY nk_box_second_point.py --selftest --mutate=$m; done
C=$R/I89-macm3
run $PY c_change_89.py $C/centre/e_300.json.gz $C/box/300/interval_0_of_1.json $C/nkp/c_300.json
run $PY c_change_89.py $C/centre/e_300.json.gz $C/box/300/interval_0_of_1.json $C/nkp/c_300.json --mutate=r10
run $PY c_change_89.py $C/centre/e_300.json.gz $C/box/300/interval_0_of_1.json $C/nkp/c_300.json --mutate=cone
TAILN=6 run $PY nk_box_second_point.py --run=$C --box="$B" --check
for m in stored e overlap cone; do run $PY nk_box_second_point.py --run=$C --box="$B" --check --mutate=$m; done
echo done
