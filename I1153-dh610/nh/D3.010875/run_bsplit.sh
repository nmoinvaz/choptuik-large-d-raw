#!/bin/bash
# #1153 D 3.010875: block_split at the M 384 start, once jac_diag's run (diag/nhd17m384.rc) has ended.
# systemd-run --user --unit=i1153bsp -p MemoryAccounting=yes -p CPUAccounting=yes -p RemainAfterExit=yes bash $PWD/run_bsplit.sh
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/D3.010875
while [ ! -f $R/diag/nhd17m384.rc ]; do sleep 30; done
echo "started $(date -u +%H:%M:%S)" > $R/block_split_m384.start
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
nice -n 10 timeout 10800 $HOME/Source/venv-1153/bin/python3 -I -u $R/block_split.py $R/nh310875_it2_D3.010875_M384.npz $R/block_split_m384 --threads 10 \
    --post $R/nh310875m384_D3.010875_M384_ckpt.npz --lam 0.0078125 --max_dz 33.85150866914879 > $R/block_split_m384.out 2>&1
rc=$?
echo $rc > $R/block_split_m384.rc
