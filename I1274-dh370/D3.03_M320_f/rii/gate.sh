#!/bin/bash
# gate.sh: stop unit rii-main-1274 if the valley |F| after the Newton step is above 1e-11
F=~/Source/choptuik-large-d-raw/I1274-dh370/D3.03_M320_f/rii
until grep -q 'newton 1:' $F/run.log 2>/dev/null; do systemctl --user is-active rii-main-1274 >/dev/null || { echo "unit ended before the Newton line"; exit 0; }; sleep 20; done
L=$(grep 'newton 1:' $F/run.log)
A=$(echo "$L" | sed -E 's/.*-> ([0-9.e+-]+),.*/\1/')
echo "$(date -u '+%F %T') $L"
if python3 -c "import sys; sys.exit(0 if float('$A') <= 1e-11 else 1)"; then echo "gate: |F| $A passes"; else echo "gate: |F| $A above 1e-11, stopping"; systemctl --user stop rii-main-1274; fi
