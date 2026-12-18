#!/bin/bash
# #360: the M = 7 C2 kit with the box runs at Taylor orders 28/16 (the order test of order_pilot/ read REMAINDER).
# The finite-difference and corner points are the order 20 kit's (../fd, ../corner), copied in so the kit skips them;
# the checks stage runs at the default orders and reads the new boxes.
OUT=/home/nathan/Source/raw-i360k/I360-dh610/ord28
K=/home/nathan/Source/t5-i360p/solver/proof/m7_c2_kit.sh
export PY=/home/nathan/Source/venv-1274/bin/python JOBS=6 CAP_BOX=9h
echo "# ord28 kit start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, commit $(git -C /home/nathan/Source/t5-i360p rev-parse --short=8 HEAD)" > "$OUT/kit.out"
CERTIFY_M_NTAY=28 CERTIFY_M_NJAC=16 bash "$K" "$OUT" setup runs >> "$OUT/kit.out" 2>&1
echo "# runs done $(date -u '+%Y-%m-%d %H:%M:%S') UTC, exit $?" >> "$OUT/kit.out"
bash "$K" "$OUT" checks >> "$OUT/kit.out" 2>&1
rc=$?
echo "# end $(date -u '+%Y-%m-%d %H:%M:%S') UTC, exit $rc" >> "$OUT/kit.out"
exit $rc
