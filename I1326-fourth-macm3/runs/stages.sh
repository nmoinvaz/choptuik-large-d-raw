#!/bin/bash
# stages.sh DIR D START.npz KF...: free p1's harmonics stage by stage; the first KF solves START as it is, each later one
# starts from the converged stage before it with harmonic KF set from KF - 4's ratio
cd /Users/nathan/Source/out-1328s4 || exit 1
dir=$1 D=$2 start=$3; shift 3
mkdir -p "$dir"
prev=$start first=1
for k in "$@"; do
  if [ $first = 0 ]; then
    ./hp.sh ratio_start.py "$prev" "$dir/start_kf$k.npz" "$k" "$k" $((k - 4)) > "$dir/start_kf$k.log" || exit 1
    prev=$dir/start_kf$k.npz
  fi
  first=0
  date -u "+stage kf $k starts %F %T"
  ./hp.sh form_s.py jump "$dir/kf$k" --D "$D" --states_s "$prev" --deg 0 --held 0 --kfreeze "$k" --mob 8 --ks 504 --kc 330 \
    --delta fit --jac qq --res qd --check qd --own 1 --tol 1e-50 --delta_tol 1e-12 --it_max 8 --halvings 2 --threads 5 \
    --disc 0 --ham 0 --allow_unraw > "$dir/kf$k.log" 2>&1
  grep -E '^ *(it [0-9]|converged|NOT converged)' "$dir/kf$k.log" | cut -c1-240
  grep -q '^ *converged; Delta' "$dir/kf$k.log" || { echo "stage kf $k did not converge"; exit 1; }
  prev=$(ls "$dir/kf$k"/jump_s_D*.npz)
done
date -u "+stages end %F %T"
