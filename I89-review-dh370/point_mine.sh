#!/bin/bash
# the point script on my records: --check (the stored CSV), then the four controls
O=/home/nathan/Source/out-89rev; cd /home/nathan/Source/choptuik-89rev/solver/inner_conv; source $O/box_parts.env; export OPENBLAS_NUM_THREADS=1
P=/home/nathan/Source/venv-1326m/bin/python
nice -n 10 $P nk_box_second_point.py --run=$O/run_mine --box="$BOX" --check > $O/logs/point_mine_check.log 2>&1; echo "check exit $?" >> $O/logs/point_mine_status.log
for m in stored e overlap cone; do nice -n 10 $P nk_box_second_point.py --run=$O/run_mine --box="$BOX" --mutate=$m > $O/logs/point_mine_$m.log 2>&1; echo "$m exit $?" >> $O/logs/point_mine_status.log; done
nice -n 10 $P faulty_copies_89.py --run=$O/run_mine --box="$BOX" --only=join_d_1e4,box_d_1e14 --out=/tmp/f89b.csv > $O/logs/faulty_copies_mine.log 2>&1; echo "faulty exit $?" >> $O/logs/point_mine_status.log
echo done >> $O/logs/point_mine_status.log
