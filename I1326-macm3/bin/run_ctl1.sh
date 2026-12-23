#!/bin/sh
# the other three corners of #1272's winding cell (1,1) and the known zero, one evaluation each from the stored record;
# the first corner runs at twice the rate limit (--num_rate=4), to test it against the stored r1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=$HOME/Source/out-1326x
P=$HOME/Source/venv-1274/bin/python
R=$O/raw_in/I1272-mm5-wind/ctl_pts
cd $HOME/Source/choptuik-1326x/solver/proof || exit 1
one() {
  name=$1 A=$2 w=$3 from=$4
  shift 4
  caffeinate -is nice -n 19 $P -u m7_wind.py tune --A=$A --w=$w --from=$from --max_evals=1 --quad=0 \
    --out=$O/ctl/$name.json --log=$O/ctl/$name.log "$@"
  echo "$name exit $?"
}
one c21_rate4 2.7220 0.9990 $R/i2_j1.json --num_rate=4
one c12 2.7170 1.0015 $R/i1_j2.json
one c22 2.7220 1.0015 $R/i2_j2.json
Z=$($P -I -c 'import json; print(*json.load(open("data/M7_zero_mp.json"))["zero"][:2])')
one zero ${Z% *} ${Z#* } $HOME/Source/choptuik-1326x/solver/proof/data/M7_zero_mp.json
