#!/bin/bash
# gate.sh (t5's m489 rule of dh370's W56 run, with the m494 change to step 1, as in order m508): step 1 stops the unit i1274s320 only if it cuts max abs F by less than 3x AND max abs F after it is above 1e-26.
# Step 2 passes if max abs F after it is at most 1e-26 (the factor goes on). Above 1e-26 the unit is stopped before the factor, no restart: report to t5, who decides.
F=$HOME/Source/choptuik-large-d-raw/I1274-dh170/d300734375_a320_h21
U=i1274s320
PY=$HOME/Source/venv-m937/bin/python
for k in 1 2; do
  until grep -q "newton $k:" $F/rii_a320_block.log 2>/dev/null; do
    systemctl --user is-active -q $U || { echo "unit ended before newton $k"; exit 0; }; sleep 20; done
  L=$(grep "newton $k:" $F/rii_a320_block.log); B=$(echo "$L" | sed -E 's/.*\|F\| ([0-9.e+-]+) ->.*/\1/'); A=$(echo "$L" | sed -E 's/.*-> ([0-9.e+-]+),.*/\1/')
  echo "$(date -u '+%F %T') $L"
  cut3=$($PY -I -c "print(1 if float('$A') <= float('$B')/3 else 0)")
  if [ $k = 1 ]; then
    low=$($PY -I -c "print(1 if float('$A') <= 1e-26 else 0)")
    if [ $cut3 = 1 ]; then echo "gate 1: |F| $B -> $A, cut at least 3x, goes on to step 2"
    elif [ $low = 1 ]; then echo "gate 1: |F| $B -> $A, cut less than 3x but at most 1e-26, goes on to step 2"
    else echo "gate 1: |F| $B -> $A, cut less than 3x and above 1e-26, stopping"; systemctl --user stop $U; exit 0; fi
  else
    if $PY -I -c "import sys; sys.exit(0 if float('$A') <= 1e-26 else 1)"; then echo "gate 2: |F| $A passes (at most 1e-26), goes on to the factor"; exit 0; fi
    systemctl --user stop $U
    echo "gate 2: |F| $B -> $A above 1e-26, stopped before the factor, no restart (t5 decides)"; exit 0
  fi
done
