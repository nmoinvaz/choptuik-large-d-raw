#!/bin/bash
cd ~/Source/choptuik-large-d-raw-i1153/I1153-macm3/m384b
source ~/Source/venv-macm3-i1153b/bin/activate
for f in nh_seed384_D3.0280 nh_seed384_D3.0160 nh_seed384_D3.0155 mut_seed384_D3.0155 nh10_seed384_D3.0155; do
  nice -n 10 caffeinate -is python -I ~/Source/choptuik-i1153m3b/hp/i1153/jac_diag.py nh/$f.npz nh/res --blocks_only --threads 4 --tag $f > nh/res_$f.log 2>&1
  echo "$f exit $?" >> nh/res_all.log
done
echo done >> nh/res_all.log
