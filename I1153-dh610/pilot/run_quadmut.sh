#!/usr/bin/env bash
# #1153: the two mutation controls of quad_check.py (each must exit 1), 2 threads. systemd-run --user --unit=i1153quadmut bash <this file>
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
source ~/Source/venv-1153/bin/activate
cd $HOME/Source/choptuik-1153/hp
for m in Dswap zswap; do
  nice -n 10 python3 -I i1153/quad_check.py $RAW --threads 2 --mutate=$m > $RAW/quad_check_$m.log 2>&1; echo $? > $RAW/quad_check_$m.rc
done
