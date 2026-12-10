#!/bin/bash
# The AGENTS.md bit checks of 213ce8e13 against the stored references (t5, #1236)
R=$HOME/Source/i1236-dh370-work/bump213_refs
OUT=$HOME/Source/i1236-raw-stage/I1236-dh370/bump213
PY=$HOME/Source/venv-bump213/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd $HOME/Source/choptuik-bump213/hp || exit 2
run() { name=$1; shift; s=$(date +%s); nice -n 10 "$PY" highm_check.py "$@" > "$OUT/$name.log" 2>&1; e=$?; echo "$name $e $(( $(date +%s) - s )) s" >> "$OUT/exit_codes.txt"; }
run ref ref --compare=$R/I1169-dh370/ref_md690/ref_md690.json --Ms=8,16,32,48,64,80,96,128
run scaled scaled --compare=$R/T81/scaled_main.json
run jets jets --compare=$R/I1169-dh170/jets_md680/jets_md680.json
run jets_control jets --compare=$R/I1169-dh170/jets_md680/jets_md680.json --mutate=kappa
run lu lu --inputs=$R/I1169-dh170/jets_md680/jets_md680.json --compare=$R/I1238-mac/lu/lu_md720.json
run lu_control lu --inputs=$R/I1169-dh170/jets_md680/jets_md680.json --compare=$R/I1238-mac/lu/lu_md720.json --mutate=norefine --Ms=32
run block block
run block_pivot block --mutate=pivot --expect_fail
run block_link block --mutate=link --expect_fail
echo "done $(date -u '+%F %R')" > "$OUT/checks.done"
