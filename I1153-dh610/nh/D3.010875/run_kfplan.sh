#!/bin/bash
# #1153 D 3.010875: the kernel's own plan at M 384 for the exact resample of the M 320 s state, kfreeze 346 and 320. systemd-run --user --unit=i1153kfp bash $PWD/run_kfplan.sh
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/D3.010875
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
for kf in 346 320; do
  nice -n 10 $HOME/Source/venv-1153/bin/python3 -I -u $R/plan_all.py $R/kf/kfs_M384_kf$kf.npz $R/kf/kfp_M384_kf$kf.npz --threads 4 > $R/kf/kfp_M384_kf$kf.out 2>&1
  rc=$?; echo $rc > $R/kf/kfp_M384_kf$kf.rc
done
