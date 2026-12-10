#!/bin/bash
# the order's checks, in turn; exit codes and wall times to logs/exit_codes.txt
B=$HOME/Source/raw-i1236-read/I1236-macm3/bump213
RAW=$HOME/Source/raw-i1236-read
source $HOME/Source/venv-macm3-i1236/bin/activate
cd $HOME/Source/choptuik-i1236m3/hp
: > $B/logs/exit_codes.txt
run() {  # NAME args...
  local n=$1; shift
  local t0=$(date +%s)
  caffeinate -is nice -n 10 python3 highm_check.py "$@" > $B/logs/$n.log 2>&1
  local rc=$?
  echo "$n rc $rc wall $(( $(date +%s) - t0 )) s: highm_check.py $*" >> $B/logs/exit_codes.txt
}
run ref ref --compare=$RAW/I1169-dh370/ref_md690/ref_md690.json --Ms=8,16,32,48,64,80,96,128
run scaled scaled --compare=$RAW/T81/scaled_main.json
run lu lu --inputs=$RAW/I1169-dh170/jets_md680/jets_md680.json --compare=$RAW/I1238-mac/lu/lu_md720.json
run lu_norefine lu --inputs=$RAW/I1169-dh170/jets_md680/jets_md680.json --compare=$RAW/I1238-mac/lu/lu_md720.json --mutate=norefine --Ms=32
run jets jets --compare=$RAW/I1169-dh170/jets_md680/jets_md680.json
run jets_kappa jets --compare=$RAW/I1169-dh170/jets_md680/jets_md680.json --mutate=kappa
run block block
run block_pivot block --mutate=pivot --expect_fail
run block_link block --mutate=link --expect_fail
echo done >> $B/logs/exit_codes.txt
