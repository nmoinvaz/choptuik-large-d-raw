export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd /Users/nathan/Source/choptuik-361mbrev/solver/inner_conv || exit 2
O=/Users/nathan/Source/out-361; P1=$O/nk/box1/poly.json; P2=$O/nk/box1p/poly.json; B=$O/mb2
for f in top top2 top3; do ( nice -n 10 /Users/nathan/Source/venv-1128m/bin/python mode_box_review.py norms $P2 $B/b1_m01_$f.jsonl --J=30 --points=4 > $B/join/norms_$f.log 2>&1; echo "$f rc $? | $(tail -n 1 $B/join/norms_$f.log | cut -c1-160)" ) & done
( nice -n 10 /Users/nathan/Source/venv-1128m/bin/python mode_box_review.py norms $P2 $B/b1_m01_top3.jsonl --J=30 --points=2 --mutate=noE > $B/join/norms_noE.log 2>&1; echo "noE rc $? | $(tail -n 1 $B/join/norms_noE.log | cut -c1-160)" ) &
wait; echo "norms30 end"
