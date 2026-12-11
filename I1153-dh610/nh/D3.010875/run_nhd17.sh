#!/bin/bash
# #1153 D 3.010875: jac_diag at M 384 on the start of the M 384 call (the kernel's own plan). systemd-run --user --unit=i1153nhd17 -p MemoryAccounting=yes -p CPUAccounting=yes -p RemainAfterExit=yes bash run_nhd17.sh
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/D3.010875
mkdir -p $R/diag
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
nice -n 10 $HOME/Source/venv-1153/bin/python3 -u i1153/jac_diag.py $R/nh310875_it2_D3.010875_M384.npz $R/diag --tag nhd17m384 --threads 8 > $R/diag/nhd17m384.out 2>&1
rc=$?
echo $rc > $R/diag/nhd17m384.rc
