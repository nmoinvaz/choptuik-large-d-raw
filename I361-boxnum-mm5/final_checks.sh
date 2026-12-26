# every mutation and check of the box numbers, one process at a time, with its exit code
cd /Users/nathan/Source/choptuik-361num/solver/inner_conv || exit 1
O=/Users/nathan/Source/out-361num; S=/Users/nathan/Source/out-361; R=/Users/nathan/Source/choptuik-361num
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
py() { nice -n 15 /Users/nathan/Source/venv-1326k/bin/python -I -B "$@"; }
run() { log=$O/logs/$1.log; shift; py "$@" > $log 2>&1; rc=$?; echo "${log##*/}: exit $rc"; grep -E "^FAIL|^PASS|^ok|^rounding|^selftest|--mutate|^yDist|^recDist|Error" $log | head -8 | cut -c1-220; }
run norms2 nk_box_norms.py $O/raw/box2 $S/nk/box2 --box=2 --nodes=0
run norms2_mut nk_box_norms.py $O/raw/box2 $S/nk/box2 --box=2 --nodes=0 --mutate=ulp
run norms4_node5 nk_box_norms.py $O/raw/box4/box4 $O/raw/box4/box4 --nodes=5 --code=$1
run check123 nk_box_numbers.py check data $S/nk/box1c $S/nk/box2 $S/nk/box3t110 --raw=$O
run check123_nearest nk_box_numbers.py check data $S/nk/box1c $S/nk/box2 $S/nk/box3t110 --raw=$O --mutate=nearest
run gen_selftest $R/lean/tools/gen_nk_box_numbers.py --selftest
run gen_write $R/lean/tools/gen_nk_box_numbers.py --boxes=1,2,3
run gen_check $R/lean/tools/gen_nk_box_numbers.py --boxes=1,2,3 --check
for m in q res ydist rec rho high; do run gen_mut_$m $R/lean/tools/gen_nk_box_numbers.py --boxes=1,2,3 --check --mutate=$m; done
run mutate_rho nk_box_numbers.py box 1 $S/nk/box1c $S/nk/box1c /dev/null --nodes=0 --mutate=rho --code=$S/boxcode8
run mutate_te_box2 nk_box_numbers.py box 2 $O/raw/box2 $S/nk/box2 /dev/null --nodes=0,1 --mutate=te
run plain_box2 nk_box_numbers.py box 2 $O/raw/box2 $S/nk/box2 /dev/null --nodes=0,1
POLY="$S/nk/box1c $O/raw/box2 $S/nk/box3t110 $O/raw/box4/box4"
run extra_check nk_box_numbers.py extra $POLY $O/raw/inf/CENTER.json data/nk_box_extra.json --check
run extra_down nk_box_numbers.py extra $POLY $O/raw/inf/CENTER.json data/nk_box_extra.json --check --mutate=down
date -u
