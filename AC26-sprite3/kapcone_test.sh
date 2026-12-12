#!/bin/bash
source ~/venv/bin/activate
cd ~/wac26
nice -n 10 python3 solver/proof/wavemap_f1_enclose.py enclose --center ~/outac26/centre_f1.json --mutate coef_kap_cone --expect-fail > ~/outac26/tmp_kc.log 2>&1
echo "f1 coef_kap_cone exit=$?"; grep -E "FAIL|^RESULT" ~/outac26/tmp_kc.log | cut -c1-230
nice -n 10 python3 solver/proof/wavemap_f1_enclose.py enclose --profile f0 --mutate coef_kap_cone --expect-fail > ~/outac26/tmp_kc0.log 2>&1
echo "f0 coef_kap_cone exit=$?"; grep -E "FAIL|^RESULT" ~/outac26/tmp_kc0.log | cut -c1-230
nice -n 10 python3 solver/proof/wavemap_f1_enclose.py enclose --center ~/outac26/centre_f1.json > ~/outac26/tmp_base2.log 2>&1
echo "base exit=$?"; grep -E "FAIL|^RESULT" ~/outac26/tmp_base2.log | cut -c1-200
