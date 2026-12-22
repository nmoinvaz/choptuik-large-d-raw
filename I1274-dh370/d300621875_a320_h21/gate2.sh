#!/bin/bash
# gate2.sh (#1274): the one Newton step stops the unit i1274w150 before the factor if max abs F after it is above 1e-25 (README, Amendment). No restart.
F=~/Source/choptuik-large-d-raw/I1274-dh370/d300621875_a320_h21
until grep -q "newton 1:" $F/run.log 2>/dev/null; do
  systemctl --user is-active i1274w150 >/dev/null || { echo "unit ended before newton 1"; exit 0; }; sleep 20; done
L=$(grep "newton 1:" $F/run.log); B=$(echo "$L" | sed -E 's/.*\|F\| ([0-9.e+-]+) ->.*/\1/'); A=$(echo "$L" | sed -E 's/.*-> ([0-9.e+-]+),.*/\1/')
echo "$(date -u '+%F %T') $L"
if python3 -c "import sys; sys.exit(0 if float('$A') <= 1e-25 else 1)"; then echo "gate 1: |F| $B -> $A passes (at most 1e-25), goes on to the factor"
else echo "gate 1: |F| $B -> $A above 1e-25, stopped before the factor (report, no restart)"; systemctl --user stop i1274w150; fi
