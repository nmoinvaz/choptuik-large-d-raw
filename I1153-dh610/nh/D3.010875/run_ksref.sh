#!/bin/bash
# #1153 D 3.010875: ks probe again with --ref (jac_diag's F, bit for bit). systemd-run --user --unit=i1153ksr -p MemoryAccounting=yes -p CPUAccounting=yes -p RemainAfterExit=yes bash $PWD/run_ksref.sh
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/D3.010875
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
nice -n 10 $HOME/Source/venv-1153/bin/python3 -I -u $R/ks_probe.py $R/nh310875_it2_D3.010875_M384.npz $R/ks_probe_m384_ref --threads 4 --ref $R/diag/nhd17m384_D3.010875_M384_F.npz > $R/ks_probe_m384_ref.out 2>&1
rc=$?
echo $rc > $R/ks_probe_m384_ref.rc
