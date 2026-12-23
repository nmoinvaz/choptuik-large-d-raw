#!/bin/zsh
# the stored records of b5_path_review_*.json again, with the changed code (defaults)
cd ~/w366x/solver/proof
O=$HOME/out366x/ctl2; mkdir -p $O
D() { echo "$1 exit $2" >> $O/done.txt }
nice -n 10 ~/venv/bin/python b5_path_review.py domain > $O/domain.log 2>&1; D domain $?
nice -n 10 ~/venv/bin/python b5_path_review.py domain --below=0.05 > $O/domain_below.log 2>&1; D "domain --below=0.05 (1 = caught)" $?
nice -n 10 ~/venv/bin/python b5_path_review.py label --h=4 --numax=13 --json=$O/label.json --chain=$O/labelchain.json > $O/label.log 2>&1; D label $?
nice -n 10 ~/venv/bin/python b5_path_review.py flow --json=$O/flow.json --chain=$O/flowchain.json > $O/flow.log 2>&1; D flow $?
nice -n 10 ~/venv/bin/python b5_path_review.py flow --box=1.01e-6,1e-6 --start=b5_bounds_k0.3_Z0.0020936_L79_box_rp0.141.json --json=$O/flow_box.json --chain=$O/flowchain_box.json > $O/flow_box.log 2>&1; D flow_box $?
nice -n 10 ~/venv/bin/python b5_path_review.py label --mutate=dropP > $O/label_dropP.log 2>&1; D "label --mutate=dropP (1 = caught)" $?
nice -n 10 ~/venv/bin/python b5_path_review.py label --mutate=sign > $O/label_sign.log 2>&1; D "label --mutate=sign (1 = caught)" $?
nice -n 10 ~/venv/bin/python b5_path_review.py flow --mutate=dropP > $O/flow_dropP.log 2>&1; D "flow --mutate=dropP (1 = caught)" $?
nice -n 10 ~/venv/bin/python b5_path_review.py flow --mutate=sign > $O/flow_sign.log 2>&1; D "flow --mutate=sign (1 = caught)" $?
nice -n 10 ~/venv/bin/python b5_path_review.py series > $O/series.log 2>&1; D series $?
nice -n 10 ~/venv/bin/python b5_path_review.py planted > $O/planted.log 2>&1; D planted $?
