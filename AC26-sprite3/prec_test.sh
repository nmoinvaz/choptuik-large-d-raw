#!/bin/bash
source ~/venv/bin/activate
cd ~/wac26
for p in 256 1024; do
  nice -n 10 python3 solver/proof/wavemap_f1_enclose.py enclose --center ~/outac26/centre_f1.json --prec $p > ~/outac26/controls/X_prec$p.log 2>&1
  echo "prec $p exit=$?"; grep -E "RESULT f|^RESULT|FAIL" ~/outac26/controls/X_prec$p.log | cut -c1-200
done
