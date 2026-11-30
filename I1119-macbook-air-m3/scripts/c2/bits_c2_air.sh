#!/bin/bash
# #1119 step 4, cut 2 on macbook-air-m3: hashes of form S's dd and qd Jacobians with n tangents per evaluation (Dun<n>, Qun<n>) against
# step 3's stored hashes, with the relaxed horizon sums on.
#   bits_c2.sh QUEUE OUTDIR      QUEUE lines: T n set
#     set: dd_S13 (D 1291, 2 parts), qd_S13 (4 parts), dd_S66 (D 6666), qd_S66 (no step 3 reference: compared with its own
#          n = 1 row, the one-tangent kernel), mut_dd_S13 and mut_qd_S13 (control 25, tangents read in reverse: must DIFFER)
# Each run writes OUTDIR/<set>_t<T>_n<n>.json; one run at a time, nice 10. A file raw/STOP_c2 ends the list before the next row
# (so a row is never cut short); hashes do not depend on the thread count, so every row is compared with the same reference.
R=$HOME/Source/i1119
C=$R/c2
PY=$HOME/Source/i1122/venv/bin/python   # t58's venv: only run, never modified
export PATH=$HOME/.cargo/bin:/opt/homebrew/bin:$PATH PYTHONDONTWRITEBYTECODE=1
Q=$1; OUT=$2
mkdir -p "$OUT"; cd $R/hp_c2/hp || exit 2
export HP_HORIZON_RELAXED=1 PYTHONPATH=$R/site_c2
while [ ! -e $R/raw/build_c2_done.txt ]; do
  [ -e $R/raw/build_c2/exit.txt ] && ! grep -q '^exit 0' $R/raw/build_c2/exit.txt && { echo 'build failed'; exit 1; }
  sleep 30
done
fail=0
while read -r T n set; do
  case "$set" in ''|'#'*) continue;; esac
  [ -e $R/raw/STOP_c2 ] && { echo "stopped by raw/STOP_c2 before $set t$T n$n"; exit 0; }
  mut=0; args=""
  case "$set" in
    mut_*) mut=25; base=${set#mut_};;
    *) base=$set;;
  esac
  case "$base" in
    dd_S13) state=S13; kss=300,600; ref=$C/bits_rx/rx_win_S13_j2.json; args="--jac=2";;
    qd_S13) state=S13; kss=300,600; ref=$C/bits_rx/rx_win_S13_j4.json; args="--jac=4";;
    dd_S66) state=S66; kss=400; ref=$C/bits_rx/rx_win_S66_j2.json; args="--jac=2";;
    qd_S66) state=S66; kss=400; ref=$OUT/qd_S66_t4_n1.json; args="--jac=4";;
    *) echo "bad set $set"; continue;;
  esac
  [ $mut != 0 ] && args="$args --mutate=$mut"
  name=${set}_t${T}_n$n
  if [ ! -s "$OUT/$name.json" ]; then
    nice -n 10 $PY -X utf8 $C/meas/ks_bits.py "$R/state/$state.npz" "$kss" --threads=$T --parts=8 $args --tangents=$n \
      --out="$OUT/$name.json" > "$OUT/$name.txt" 2>&1 || { echo "RUN FAIL $name"; fail=1; continue; }
  fi
  s=$($PY -c "import json,sys; r=json.load(open('$OUT/$name.json')); print(' '.join('J_s=%s' % x.get('J_s') for x in r))")
  if [ ! -s "$ref" ]; then echo "NOREF  $name ($s)"; continue; fi
  if $PY $C/meas/compare_bits.py "$ref" "$OUT/$name.json" > "$OUT/$name.cmp" 2>&1; then r=SAME; else r=DIFFER; fi
  if [ $mut != 0 ]; then
    if [ $r = DIFFER ]; then echo "CONTROL OK (differs) $name ($s)"; else echo "CONTROL FAIL (same) $name ($s)"; fail=1; fi
  else
    echo "$r   $name vs $(basename $ref) ($s)"; [ $r = SAME ] || fail=1
  fi
done < "$Q"
echo "bits_c2 done, fail=$fail"
exit $fail
