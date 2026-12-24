#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1
PY="nice -n 10 $HOME/venv/bin/python"; H=$HOME/hf25; R=$H/redo4; mkdir -p $R/pts; cd ~/whf/solver/inner_stokes; touch $H/redo4.jsonl
$PY - <<'P'
import json
H="/home/sprite/hf25/"
keep=[l for l in open(H+"gap4/g_grid.jsonl") if (round(float(json.loads(l)["A"]),6),round(float(json.loads(l)["w"]),6)) not in ((2.45,1.8),(3.75,1.8))]
open(H+"redo4/seed.jsonl","w").writelines(keep); print(len(keep))
P
S="third_zero.py points --procs=4 --max_move=0.05 --rho=0.12 --M=3 --h_lin=1e30 --prec=128 --num_tol=1e-22 --num_n=20 --dir=$R/pts"
printf '2.45,1.85\n3.75,1.85\n2.4,1.8\n3.7,1.8\n' > $R/a.txt; printf '2.45,1.8\n3.75,1.8\n' > $R/b.txt
$PY $S --grid=$R/seed.jsonl --list=$R/a.txt --out=$R/mid.jsonl | tail -2
$PY $S --grid=$R/seed.jsonl --grid=$R/mid.jsonl --list=$R/b.txt --out=$H/redo4.jsonl | tail -2
$PY third_zero.py cells --grid=$H/gap4/g_grid.jsonl --grid=$H/redo4.jsonl --A=1.65,0.1,24 --w=1.80,0.1,8 --cells=$R/cells.csv --expect=0; echo "area 4 with the two points redone rc $?"
echo "== done redo4"
