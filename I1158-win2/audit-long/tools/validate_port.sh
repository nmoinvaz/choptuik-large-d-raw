#!/bin/bash
# validate_port.sh: runs six cheap units of dh370's audit through audit_run_win.py (out: validation/) and compares each result with
# dh370's results/<id>.json (compare_validation.py). Four reproduced equal on Linux, two differed (the two float64 ones may differ by platform).
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export AUDIT_WORK=D:/choptuik-i1158-audit-work AUDIT_CHECKOUT=D:/choptuik-i1158w/solver/proof AUDIT_PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
T=/d/choptuik-i1098-raw-live/I1158-win2/audit-long/tools
PYW=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
cd $T
$PYW audit_run_win.py dh370_units/units_b.py --jobs=3 --out=../validation \
  --only=am_A_M2_d2check_M5_1e-10_mutate_fd,am_A_M2_krawczyk_M5_1e-10_best,am_A_M2_d2mid_M5_1e-10,am_A_M2_krawczyk_M3_1e-6,am_A_M2_structure_M5
$PYW audit_run_win.py dh370_units/units_c.py --jobs=1 --out=../validation --only=c_sc_M5_selftest
echo "validation runs done $(date -u '+%F %T') UTC"
