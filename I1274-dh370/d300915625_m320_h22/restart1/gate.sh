#!/bin/bash
# the same 1e-26 gate on the restart's one Newton step: stop the unit chain-h22g-r1-1274 before the factor if max abs F after it is above 1e-26
R=~/Source/choptuik-large-d-raw/I1274-dh370/d300915625_m320_h22/restart1
until grep -q "newton 1:" $R/run.log 2>/dev/null; do
  systemctl --user is-active chain-h22g-r1-1274 >/dev/null || { echo "unit ended before newton 1"; exit 0; }; sleep 20; done
L=$(grep "newton 1:" $R/run.log); A=$(echo "$L" | sed -E 's/.*-> ([0-9.e+-]+),.*/\1/')
echo "$(date -u '+%F %T') $L"
if python3 -c "import sys; sys.exit(0 if float('$A') <= 1e-26 else 1)"; then echo "gate r1: |F| $A passes (at most 1e-26), goes on to the factor"; else echo "gate r1: |F| $A above 1e-26, stopping before the factor"; systemctl --user stop chain-h22g-r1-1274; fi
