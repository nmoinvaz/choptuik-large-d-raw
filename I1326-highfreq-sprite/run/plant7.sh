N=7; D=/home/sprite/out1326hf/raw/I1326-highfreq-sprite; PROCS=1; CPU=360; G=$D/gap$N; SEEDS=(--seed=/home/sprite/out1326hf/raw/I1326-highfreq-sprite/seed3/g_grid.jsonl); export OPENBLAS_NUM_THREADS=1 PYTHONUNBUFFERED=1; PY="nice -n 10 /home/sprite/venv/bin/python"
# the plant check's midpoints (gap_count.py plant): the planted zero makes cells REFINE that the real values left CLEAR
for round in 0 1 2 3 4 5; do
  $PY gap_count.py plant --dir="$D" --gaps="$N" --need="$G"
  cp "$G/need$N.txt" "$G/list.txt"
  echo "== gap $N plant round $round: $(wc -l < "$G/list.txt") points $(date -u +%H:%M:%S)"
  [ -s "$G/list.txt" ] || break
  $PY hf_points.py run "${SEEDS[@]}" --grid="$G/g_grid.jsonl" --list="$G/list.txt" --dir="$G/pts" --procs="$PROCS" \
    --cpu_limit="$CPU" --M=3 --rho=0.12 --prec=128 --num_tol=1e-22 --num_n=20 --h_lin=1e30 --num_rate=1e6 || exit $?
done
$PY gap_count.py plant --dir="$D" --gaps="$N"; echo "plant exit $?"
