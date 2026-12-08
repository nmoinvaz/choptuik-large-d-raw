#!/usr/bin/env bash
# #1153, D 3.020 at M 320: restart from the floor_cut fail state of the third unit (t5, 8 Dec 2026), same code and A 1.45e-3, the march's
# rules for a last D (to 1e-28, floor_cut 10, then one replan). The state each call starts from is kept as mqf_D3.0200_M320_pre<k>.npz.
# Run as: systemd-run --user --unit=i1153mqf-m320 -p RuntimeMaxSec=259200 bash <this file>
set -u
M=/home/nathan/Source/choptuik-large-d-raw/I1153-dh610/march
cd $HOME/Source/choptuik-1153-renode/hp && source ~/Source/venv-1153/bin/activate
cp -n $M/mq_D3.0200_M320_fail.npz $M/mqf_D3.0200_M320_pre1.npz
python3 -I i1153/save_pre.py $M/mqf_D3.0200_M320_ckpt.npz $M/mqf_D3.0200_M320_pre --poll 20 >> $M/mqf_save_pre.log 2>&1 &
W=$!
nice -n 10 python3 -u i1153/pilot.py $M/mq_D3.0200_M320_fail.npz $M --it_max 12 --tag mqf --threads 10 --start_max 0.4 --min_cut 2 \
  --gate_calls 3 --gate_F 1e-3 > $M/i1153mqf.out 2>&1; rc=$?
echo $rc > $M/i1153mqf.rc
sleep 40; kill $W
[ $rc = 0 ] || exit 1
[ "$(jq -r .converged $M/mqf_D3.0200_M320.json)" = true ] || { echo "the restart did not converge: $(jq -r .reason $M/mqf_D3.0200_M320.json)" > $M/mqf_stopped.txt; exit 1; }
[ "$(jq -r .A $M/mqf_D3.0200_M320.json)" = 0.00145 ] || { echo "the solve ran at another A" > $M/mqf_stopped.txt; exit 1; }
nice -n 10 python3 -u i1153/pilot.py $M/mqf_D3.0200_M320.npz $M --replan --tag mqfr --threads 10 > $M/i1153mqf-replan.out 2>&1
echo $? > $M/i1153mqf-replan.rc
