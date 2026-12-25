#!/usr/bin/env bash
# the cheap checks and their planted faults; one line per run: command, exit code, decisive line
cd ~/w361box4rev/solver/inner_conv || exit 2
IN=/home/sprite/in361box4; D=$IN/join/box4; PY=~/venv/bin/python
run() { out=$("$@" 2>&1); rc=$?; c="${*//\/home\/sprite\//~/}"; echo "[exit $rc] ${c//\~\/venv\/bin\/python/python} :: $(echo "$out" | grep -v '^$' | tail -1 | cut -c1-200)"; }
run $PY review_box4.py join $D $IN/box4-join.log
for m in nofactor cosround dropnode endpoint; do run $PY review_box4.py join $D $IN/box4-join.log --mutate=$m; done
run $PY review_box4.py cover $D
for m in gap dropnode endpoint; do run $PY review_box4.py cover $D --mutate=$m; done
run $PY review_box4.py centres $D $IN/centres/box4
run $PY review_box4.py centres $D $IN/centres/box4 --mutate=centre
run $PY review_box4.py end $D 5.66e9
run $PY review_box4.py end $D 5.66e9 --mutate=end
run $PY review_box4.py end $D 7e10
run $PY review_box4.py delta $D ../../hp/data/delta_all.csv
for m in csvshift endpoint; do run $PY review_box4.py delta $D ../../hp/data/delta_all.csv --mutate=$m; done
run $PY review_box4.py join34 $D $IN/box3 0.8825 1.95e9 2.45e-12 7.11e-13
run $PY review_box4.py join34 $D $IN/box3 0.8825 1.95e9 2.45e-12 7.11e-13 --mutate=shift
args=(4 $D 55 $IN/box4-join.log --center=$IN/box4-join-center.log --inverse0=$IN/box4-join-inverse0.log --code=$IN/logs/code --Jc=130 --Mc=71 --M2=131 --dN=170 --d1=28)
run $PY nk_box_record.py "${args[@]}" --check
run $PY nk_box_record.py "${args[@]}" --check --mutate=z
run $PY review_box4.py wide $D 90 130 /home/sprite/out361box4rev/wide_cache.jsonl 0,1,2,3,4,54
run $PY review_box4.py wide $D 90 130 /home/sprite/out361box4rev/wide_cache.jsonl 0,1,2,3,4,54 --mutate=wrongnode
