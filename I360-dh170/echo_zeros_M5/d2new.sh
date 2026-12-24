#!/bin/bash
# d2new.sh BOX NAME : d2check (and its fd mutation) and the four entries' deviations, stored 1e-22 differences
source /home/nathan/Source/out-360s5/env.sh
BOX=$1; N=$2; FD=data/A_M2_fd_M5_s2b.json
for mut in "" "--mutate=fd"; do
  $PY certify_M2.py d2check --box=$BOX --fd=$FD $mut > $OUT/logs/d2new_$N${mut#--mutate=}.log 2>&1; echo "rc $? ${mut:-none}: $(head -1 $OUT/logs/d2new_$N${mut#--mutate=}.log | cut -c1-330)"
done
$PY $OUT/d2rows.py $BOX $FD | awk 'NR==1 || ($2=="0"&&$3=="0"&&$4=="5") || ($2=="0"&&$3=="1"&&$4=="5") || ($2=="1"&&$3=="1"&&$4=="5") || ($2=="1"&&$3=="1"&&$4=="4") || /^entries/' | cut -c1-170
