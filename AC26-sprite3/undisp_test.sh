#!/bin/bash
source ~/venv/bin/activate
cd ~/wac26
nice -n 10 python3 solver/proof/wavemap_f1_enclose.py enclose --center ~/outac26/centre_f1.json > ~/outac26/tmp_base.log 2>&1
echo "base exit=$?"; grep -E "planted Krawczyk|dual-number|FAIL|^RESULT" ~/outac26/tmp_base.log | cut -c1-220
for m in k_pointJ dual_mul k_sign k_noB; do
  nice -n 10 python3 solver/proof/wavemap_f1_enclose.py enclose --center ~/outac26/centre_f1.json --mutate $m --expect-fail > ~/outac26/tmp_$m.log 2>&1
  echo "undisplaced $m exit=$?  $(grep '^RESULT:' ~/outac26/tmp_$m.log)"; grep -E "FAIL" ~/outac26/tmp_$m.log | cut -c1-200 | head -3
done
