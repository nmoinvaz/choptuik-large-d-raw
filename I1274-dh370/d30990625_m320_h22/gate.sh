#!/bin/bash
# gate.sh (t5's rule, hc m377 18:03 UTC): step 1 stops the unit chain-h22d-1274 only if it cuts max abs F by less than 3x;
# step 2 stops it before the factor if max abs F after it is above 1e-26
F=~/Source/choptuik-large-d-raw/I1274-dh370/d30990625_m320_h22
for k in 1 2; do
  until grep -q "newton $k:" $F/run.log 2>/dev/null; do
    systemctl --user is-active chain-h22d-1274 >/dev/null || { echo "unit ended before newton $k"; exit 0; }; sleep 20; done
  L=$(grep "newton $k:" $F/run.log); B=$(echo "$L" | sed -E 's/.*\|F\| ([0-9.e+-]+) ->.*/\1/'); A=$(echo "$L" | sed -E 's/.*-> ([0-9.e+-]+),.*/\1/')
  echo "$(date -u '+%F %T') $L"
  if [ $k = 1 ]; then
    if python3 -c "import sys; sys.exit(0 if float('$A') <= float('$B')/3 else 1)"; then echo "gate 1: |F| $B -> $A, cut at least 3x, goes on to step 2"; else echo "gate 1: |F| $B -> $A, cut less than 3x, stopping"; systemctl --user stop chain-h22d-1274; exit 0; fi
  else
    if python3 -c "import sys; sys.exit(0 if float('$A') <= 1e-26 else 1)"; then echo "gate 2: |F| $A passes (at most 1e-26), goes on to the factor"; else echo "gate 2: |F| $A above 1e-26, stopping before the factor"; systemctl --user stop chain-h22d-1274; exit 0; fi
  fi
done
