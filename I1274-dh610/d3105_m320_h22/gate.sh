#!/bin/bash
# gate.sh: stop unit chain-h22-1274-d3105-dh610 if max abs F after a Newton step is above 1e-26 (before the factor)
F=~/Source/raw-1274/I1274-dh610/d3105_m320_h22
for k in 1 2; do
  until grep -q "newton $k:" $F/run.log 2>/dev/null; do
    systemctl --user is-active chain-h22-1274-d3105-dh610 >/dev/null || { echo "unit ended before newton $k"; exit 0; }; sleep 20; done
  L=$(grep "newton $k:" $F/run.log); A=$(echo "$L" | sed -E 's/.*-> ([0-9.e+-]+),.*/\1/')
  echo "$(date -u '+%F %T') $L"
  if python3 -c "import sys; sys.exit(0 if float('$A') <= 1e-26 else 1)"; then echo "gate $k: |F| $A passes"; else echo "gate $k: |F| $A above 1e-26, stopping"; systemctl --user stop chain-h22-1274-d3105-dh610; exit 0; fi
done
