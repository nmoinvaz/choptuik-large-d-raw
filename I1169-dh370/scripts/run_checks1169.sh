#!/bin/bash
# The four bit checks of #1169 at wip/i1169-md690, against the raw-data repository's stored files.
# usage: run_checks1169.sh ref|rest
R=$HOME/Source/rawpush.old300
D=$HOME/Source/choptuik-large-d-raw/I1169-dh370
OUT=$D/checks
PY=$HOME/Source/venv-1169/bin/python
cd $HOME/Source/choptuik-1169md/hp || exit 2
export OPENBLAS_NUM_THREADS=1
run() { name=$1; shift; s=$(date +%s); nice -n 10 "$PY" highm_check.py "$@" > "$OUT/$name.log" 2>&1; e=$?; echo "$name $e $(( $(date +%s) - s )) s" >> "$OUT/exit_codes.txt"; }
case $1 in
ref)
  run bits_ref ref --compare=$R/I1169-dh170/resample/ref_resample_exact.json --Ms=8,16,32,48,64,80,96,128 ;;
rest)
  run bits_scaled scaled --compare=$R/T81/scaled_main.json
  run bits_lu lu --inputs=$R/I1169-dh170/jets_md680/jets_md680.json --compare=$R/I1169-dh170/lu/lu_md680.json
  run bits_lu_control lu --inputs=$R/I1169-dh170/jets_md680/jets_md680.json --compare=$R/I1169-dh170/lu/lu_md680.json --mutate=norefine --Ms=32
  run bits_jets jets --compare=$R/I1169-dh170/jets_md680/jets_md680.json
  run bits_jets_control jets --compare=$R/I1169-dh170/jets_md680/jets_md680.json --mutate=kappa ;;
esac
echo "$1 done" >> "$OUT/checks.done"
