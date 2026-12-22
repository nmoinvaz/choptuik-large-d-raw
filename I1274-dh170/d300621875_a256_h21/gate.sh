#!/bin/bash
# gate.sh (t5's m548): the one Newton step stops the unit i1274s256 before the factor if max abs F after it is above 1e-25; no restart, report to t5, who decides.
F=$HOME/Source/choptuik-large-d-raw/I1274-dh170/d300621875_a256_h21
U=i1274s256
PY=$HOME/Source/venv-m937/bin/python
until grep -q "newton 1:" $F/rii_a256_block.log 2>/dev/null; do
  systemctl --user is-active -q $U || { echo "unit ended before newton 1"; exit 0; }; sleep 20; done
L=$(grep "newton 1:" $F/rii_a256_block.log); B=$(echo "$L" | sed -E 's/.*\|F\| ([0-9.e+-]+) ->.*/\1/'); A=$(echo "$L" | sed -E 's/.*-> ([0-9.e+-]+),.*/\1/')
echo "$(date -u '+%F %T') $L"
if $PY -I -c "import sys; sys.exit(0 if float('$A') <= 1e-25 else 1)"; then echo "gate: |F| $B -> $A passes (at most 1e-25), goes on to the factor"; exit 0; fi
systemctl --user stop $U
echo "gate: |F| $B -> $A above 1e-25, stopped before the factor, no restart (t5 decides)"
