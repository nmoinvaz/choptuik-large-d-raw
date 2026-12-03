#!/bin/bash
# step 4 of #373: mapped states of the D 20.0437 and D 10 profiles under five BLAS settings, stored, then f64 kappa_w on each.
# One process at a time. Run from the checkout (branch wip/i373).
set -u
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
R=$HOME/Source/choptuik-large-d-raw-373
O=$R/I373-dh170
R91=$R/I91-mac
M=$O/mapped_states
mkdir -p $M
cd $HOME/Source/choptuik-373
VARS="v1:2:default v2:1:default v3:4:default v4:2:Sandybridge v5:2:Nehalem"
CASES="D20_24x21:gg_D20.0437_M32_Ng64:24x21 D20_32x41:gg_D20.0437_M32_Ng64:32x41 D20_32x61:gg_D20.0437_M32_Ng64:32x61 D10_24x21:gg_D10_M48_Ng48:24x21"
dump() {  # name, thr, coretype, profile, grid
  if [ "$3" = default ]; then unset OPENBLAS_CORETYPE; else export OPENBLAS_CORETYPE=$3; fi
  OMP_NUM_THREADS=$2 OPENBLAS_NUM_THREADS=$2 nice -n 10 "$PY" solver/rt/rt_map_dump.py $M/$1.npz $R91/profiles/$4.npz $5 --log $O/dumps.jsonl
  echo "exit $?"
}
for c in $CASES; do
  IFS=: read name prof grid <<< "$c"
  for v in $VARS; do
    IFS=: read vn thr core <<< "$v"
    echo "== $(date -u +%H:%M:%S) dump ${name}_$vn"; dump ${name}_$vn $thr $core $prof $grid
  done
done
echo "== $(date -u +%H:%M:%S) dump D20_24x21_v1r (repeat of v1)"; dump D20_24x21_v1r 2 default gg_D20.0437_M32_Ng64 24x21
unset OPENBLAS_CORETYPE
echo "== control 1: repeat of v1 is bit-identical (max|dz| must be 0), v2 differs from v1 (max|dz| must be above 1e-10)"
"$PY" solver/rt/rt_map_dump.py --compare $M/D20_24x21_v1.npz $M/D20_24x21_v1r.npz
"$PY" solver/rt/rt_map_dump.py --compare $M/D20_24x21_v1.npz $M/D20_24x21_v2.npz
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
for c in $CASES; do
  IFS=: read name prof grid <<< "$c"
  echo "== $(date -u +%H:%M:%S) kappa_w $name"
  nice -n 10 "$PY" solver/rt/rt_cond_w1.py $O/ensemble.jsonl $M/${name}_v1.npz $M/${name}_v2.npz $M/${name}_v3.npz $M/${name}_v4.npz $M/${name}_v5.npz --perturb=1.1e-16
  echo "exit $?"
done
echo "step4 done $(date -u +%H:%M:%S)"
