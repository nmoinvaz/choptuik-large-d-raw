#!/bin/bash
# gate.sh (t5 m494, #1274 comment 7881942508): the d300915625_m320_h22 gate with two changes.
# step 1 stops the unit i1274s256 only if it cuts max abs F by less than 3x AND max abs F after it is above 1e-26.
# step 2 passes if max abs F after it is at most 1e-26 (the factor goes on); above 1e-26 the unit is stopped before the factor and reported. No restart.
F=~/Source/choptuik-large-d-raw/I1274-dh370/d300915625_a256_h22
for k in 1 2; do
  until grep -q "newton $k:" $F/run.log 2>/dev/null; do
    systemctl --user is-active i1274s256 >/dev/null || { echo "unit ended before newton $k"; exit 0; }; sleep 20; done
  L=$(grep "newton $k:" $F/run.log); B=$(echo "$L" | sed -E 's/.*\|F\| ([0-9.e+-]+) ->.*/\1/'); A=$(echo "$L" | sed -E 's/.*-> ([0-9.e+-]+),.*/\1/')
  echo "$(date -u '+%F %T') $L"
  if [ $k = 1 ]; then
    if python3 -c "import sys; sys.exit(0 if (float('$A') > float('$B')/3 and float('$A') > 1e-26) else 1)"; then
      echo "gate 1: |F| $B -> $A, cut less than 3x and above 1e-26, stopping"; systemctl --user stop i1274s256; exit 0
    else echo "gate 1: |F| $B -> $A passes (cut at least 3x, or at most 1e-26), goes on to step 2"; fi
  else
    if python3 -c "import sys; sys.exit(0 if float('$A') <= 1e-26 else 1)"; then echo "gate 2: |F| $A passes (at most 1e-26), goes on to the factor"; exit 0; fi
    echo "gate 2: |F| $B -> $A above 1e-26, stopped before the factor (report, no restart)"; systemctl --user stop i1274s256; exit 0
  fi
done
