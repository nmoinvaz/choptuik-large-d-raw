#!/bin/bash
# the new gslow_svd.py: each control must give its wanted exit (usage: run_after.sh; from any directory)
PROOF=$HOME/Source/choptuik-370rest/solver/proof
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
R=$HOME/Source/raw-i1162
cd "$(dirname "$0")"
git -C "$HOME/Source/choptuik-370rest" rev-parse HEAD > new_base_commit
git -C "$HOME/Source/choptuik-370rest" diff HEAD -- solver/proof/gslow_svd.py | sha256sum > gslow_svd_diff.sha256
: > exits.txt
run() {  # name, wanted exit, args...
  n=$1; w=$2; shift 2
  OPENBLAS_NUM_THREADS=1 nice -n 10 $PY -u $PROOF/gslow_svd.py "$@" > "$n.log" 2>&1
  rc=$?
  echo "$n | $* | exit $rc (wanted $w) $([ $rc = $w ] && echo OK || echo MISMATCH)" | sed "s#$R/##g" >> exits.txt
}
run planted_M3 0 --planted --M=3
run planted_M5 0 --planted --M=5
run selftest 0 --selftest
run planted_M5_mut_labels 1 --planted --M=5 --mutate=labels
run planted_M3_mut_labels 1 --planted --M=3 --mutate=labels
run selftest_mut_scaled 4 --selftest --mutate=scaled
run selftest_mut_precond 4 --selftest --mutate=precond
run selftest_mut_weyl 4 --selftest --mutate=weyl
run selftest_mut_weyl_half 4 --selftest --mutate=weyl_half
run planted_M5_mut_plant 1 --planted --M=5 --mutate=plant
run planted_M5_rad1e-6 1 --planted --M=5 --plant-rad=1e-6
run M3_mut_gs 2 --B=$R/I1159-dh370/step5-F3/lemmas_M_runs/lemma6a_M3_cert_B.json --bound=1.62 --mutate=gs
run malformed 3 --B=$R/I97-macm3/lemma6a_M5_sub1e-16.json
run M5_1e-18 0 --B=$R/I103-macm3/B_M5_sub1e-18.json --bound=5.92 --json=M5_1e-18.json
run M5_1e-16 0 --B=$R/I97-macm3/B_M5_sub1e-16.json --bound=1.28e3 --attribute
run M5_1e-18_mut_scaled 4 --B=$R/I103-macm3/B_M5_sub1e-18.json --bound=5.92 --mutate=scaled
run M5_1e-18_mut_labels 1 --B=$R/I103-macm3/B_M5_sub1e-18.json --bound=5.92 --mutate=labels
echo done >> exits.txt
