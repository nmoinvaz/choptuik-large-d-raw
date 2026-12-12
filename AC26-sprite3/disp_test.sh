#!/bin/bash
source ~/venv/bin/activate
cd ~/wac26
C=<out>/centre_f1.json
S=solver/proof/wavemap_f1_enclose.py
for pair in "1e-12 1e-10" "1e-18 1e-16"; do
  set -- $pair
  nice -n 10 python3 $S enclose --center $C --displace $1 --box $2 > ~/outac26/tmp_disp.log 2>&1
  echo "== displace $1 box $2 exit=$?"
  grep -E "delta|Krawczyk|RESULT f|tail at|FAIL" ~/outac26/tmp_disp.log | cut -c1-300
done
