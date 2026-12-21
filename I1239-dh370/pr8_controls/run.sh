#!/bin/bash
# Sequence of the six PR 8 checks; each is its own systemd user unit i1239-<name>. Stops at the first unexpected exit.
RAW=$HOME/Source/choptuik-large-d-raw
OUT=$RAW/I1239-dh370/pr8_controls
HP=$HOME/Source/i1239-ctl/hp
PY=$HOME/Source/venv-i1239ctl/bin/python
PLANT=T129-win2/chain/anm_pin3_D180.5246.npz
WALL=T129-win2/chain2/pred_pin3_D194.2746.npz
cd "$OUT"
step() { # name expected-exit args...
  local name=$1 want=$2; shift 2
  local t0=$(date +%s)
  echo "$(date -u '+%F %H:%M:%S') start $name" >> "$OUT/seq.log"
  systemd-run --user --wait --collect --unit=i1239-$name --working-directory="$HP" \
    -p CPUAccounting=yes -p MemoryAccounting=yes \
    -E OMP_NUM_THREADS=1 -E OPENBLAS_NUM_THREADS=1 \
    /bin/bash -c "nice -n 10 $PY octo_corrector.py \"\$@\" > $OUT/$name.log 2>&1; echo \$? > $OUT/$name.exit; exit 0" _ "$@" > "$OUT/$name.unit.log" 2>&1
  local got=$(cat "$OUT/$name.exit" 2>/dev/null || echo none)
  echo "$(date -u '+%F %H:%M:%S') end $name exit $got expected $want wall $(( $(date +%s) - t0 )) s" >> "$OUT/seq.log"
  [ "$got" = "$want" ] || { echo "$(date -u '+%F %H:%M:%S') STOP $name: exit $got, expected $want" >> "$OUT/seq.log"; exit 1; }
}
step a_planted 0 planted $RAW $PLANT --threads 3 --out $OUT/a
DREF=$(sed -n 's/^  qd: .*Delta \([^ ,]*\), projections.*/\1/p' "$OUT/a_planted.log")
[ -n "$DREF" ] || { echo "no qd Delta in a_planted.log" >> "$OUT/seq.log"; exit 1; }
echo "$DREF" > "$OUT/a_qd_Delta.txt"
step b_planted_mutate10 1 planted $RAW $PLANT --threads 3 --mutate 10 --out $OUT/b_mutate10
step c_planted_offsetqd 1 planted $RAW $PLANT --threads 3 --qd 0 --mutate_offset qd --Delta_ref $DREF --out $OUT/c_offsetqd
step d_wall 0 wall $RAW $WALL --threads 3 --out $OUT/d
step e1_wall_offsetqd 1 wall $RAW $WALL --threads 3 --mutate_offset qd --out $OUT/e1_offsetqd
step e2_wall_mutate10 1 wall $RAW $WALL --threads 3 --mutate 10 --out $OUT/e2_mutate10
echo "$(date -u '+%F %H:%M:%S') ALLDONE" >> "$OUT/seq.log"
