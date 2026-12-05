#!/bin/bash
# Each of the four writers, once refused (output outside any raw-data checkout) and once let through:
#   with --allow_unraw (outside), and with a planted raw-data checkout (a git repo whose root holds RAW_DATA_REPO).
# usage: refuse.sh TREE CACHE SCRATCH      TREE: the repository's tree to test; CACHE: the M = 3 points file
TREE=$1; CACHE=$2; SCR=$3
PY=~/Source/venv-1169/bin/python
IS=$TREE/solver/inner_stokes
OUT=$SCR/outside                                         # no git repository above it
RAW=$SCR/planted_raw/I9999-test                          # a task folder of a planted raw-data checkout
mkdir -p $SCR/planted_raw && (cd $SCR/planted_raw && git init -q 2>/dev/null; touch RAW_DATA_REPO)
run() { echo "\$ $*"; "$@"; echo "exit $?"; echo; }
cd $IS
echo "== refused: output outside a raw task folder"
run nice -n 10 $PY argcount.py --M=1 --A=0.5,6 --wf=0.2,3 --nA=4 --nwf=4 --out=$OUT/ac
run nice -n 10 $PY value_mp.py batch $CACHE $OUT/rows.jsonl --points="9,9"
cp $CACHE $OUT/cache_copy.jsonl 2>/dev/null || { mkdir -p $OUT; cp $CACHE $OUT/cache_copy.jsonl; }
run nice -n 10 $PY value_mp.py batch $OUT/cache_copy.jsonl $OUT/rows.jsonl --points="9,9"
run nice -n 10 $PY zero_mp.py 2.5 1.2 $CACHE $OUT/zero.jsonl
run nice -n 10 $PY start_path.py --out=$OUT/start.jsonl
echo "== nothing written outside:"; ls -la $OUT
echo
echo "== let through: --allow_unraw outside (timeout 25 s: exit 124 means the writer got past the guard and was working)"
run nice -n 10 $PY value_mp.py batch $OUT/cache_copy.jsonl $OUT/rows.jsonl --points="9,9" --allow_unraw
run timeout 25 nice -n 10 $PY argcount.py --M=1 --A=0.5,6 --wf=0.2,3 --nA=4 --nwf=4 --out=$OUT/ac --allow_unraw
run timeout 25 nice -n 10 $PY zero_mp.py 2.5 1.2 $CACHE $OUT/zero.jsonl --allow_unraw
run timeout 25 nice -n 10 $PY start_path.py --out=$OUT/start.jsonl --allow_unraw
echo "== let through: a task folder of a planted raw-data checkout"
mkdir -p $RAW
cp $CACHE $RAW/cache_copy.jsonl
run nice -n 10 $PY value_mp.py batch $RAW/cache_copy.jsonl $RAW/rows.jsonl --points="9,9"
run timeout 25 nice -n 10 $PY argcount.py --M=1 --A=0.5,6 --wf=0.2,3 --nA=4 --nwf=4 --out=$RAW/ac
run timeout 25 nice -n 10 $PY zero_mp.py 2.5 1.2 $CACHE $RAW/zero.jsonl
run timeout 25 nice -n 10 $PY start_path.py --out=$RAW/start.jsonl
echo "== the writer at the planted checkout's root (not a task folder) is refused"
run nice -n 10 $PY value_mp.py batch $SCR/planted_raw/cache_copy.jsonl $SCR/planted_raw/rows.jsonl --points="9,9"
echo "== files written:"; ls -la $OUT $RAW; head -c 300 $RAW/rows.jsonl
