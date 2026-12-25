#!/usr/bin/env bash
# the runs of minutes: the residual of the center, its planted fault, the curvature probe, the margin bound
cd ~/w361box4rev/solver/inner_conv || exit 2
IN=/home/sprite/in361box4; D=$IN/join/box4; PY=~/venv/bin/python
run() { out=$("$@" 2>&1); rc=$?; echo "[exit $rc] ${*//\/home\/sprite\//~\/} :: $(echo "$out" | grep -v '^$' | tail -1 | cut -c1-200)"; }
run $PY review_box4.py center $D 90 135
run $PY review_box4.py center $D 90 135 --mutate=omega
run $PY review_box4.py curv $D 4.58e5 5.66e9 90 135
run $PY review_box4.py margin $D 1e-9
run $PY review_box4.py margin $D 1e-9 --mutate=margin
run $PY review_box4.py record $D data/nk_box4.json data/nk_box_nodes.csv $IN $IN/logs/code
run $PY review_box4.py record $D data/nk_box4.json data/nk_box_nodes.csv $IN $IN/logs/code --mutate=row
run $PY review_box4.py wide $D 90 130 /home/sprite/out361box4rev/wide_cache.jsonl 0,1,2,3,4,10,20,30,40,48,54
run $PY review_box4.py wide $D 90 130 /home/sprite/out361box4rev/wide_cache.jsonl 0,1,2,3,4,10,20,30,40,48,54 --mutate=wrongnode
