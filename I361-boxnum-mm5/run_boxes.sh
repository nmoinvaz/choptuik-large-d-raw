#!/bin/sh
# run_boxes.sh BOX...: one node per process (--keep), then the whole box from the kept rows; one thread, nice 15
set -u
W=/Users/nathan/Source/choptuik-361num/solver/inner_conv
O=/Users/nathan/Source/out-361num
S=/Users/nathan/Source/out-361
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
py() { nice -n 15 /Users/nathan/Source/venv-1326k/bin/python -I -B "$W/nk_box_numbers.py" "$@"; }
box() {
    n=$1; N=$2; poly=$3; samples=$4; shift 4
    date -u "+%Y-%m-%d %H:%M:%S box $n starts"
    i=0
    while [ $i -lt $N ]; do
        py box "$n" "$poly" "$samples" /dev/null "--nodes=$i" "--keep=$O/keep" 2>&1 | grep -E "^node $i:|^FAIL|Error|Traceback" >> "$O/logs/nodes$n.log"
        i=$((i + 1))
    done
    py box "$n" "$poly" "$samples" "$W/data/nk_box_numbers$n.json" "--raw=$O/nodes$n.npz" "--keep=$O/keep" "$@" > "$O/logs/box$n.log" 2>&1
    echo "box $n exit $?"
    date -u "+%Y-%m-%d %H:%M:%S box $n ends"
}
for b in "$@"; do
    case $b in
    1) box 1 25 "$S/nk/box1c" "$S/nk/box1c" "--code=$S/boxcode8" ;;
    2) box 2 25 "$O/raw/box2" "$S/nk/box2" ;;
    3) box 3 61 "$S/nk/box3t110" "$S/nk/box3t110" "--code=$S/boxcode14" ;;
    4) box 4 55 "$O/raw/box4/box4" "$O/raw/box4/box4" ;;
    esac
done
