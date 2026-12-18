#!/bin/bash
# reruns of the stored M = 1, 3, 5 checks of proof/A_M2.md on the branch's code, compared with the stored logs
# usage (from solver/proof): bash run.sh OUTDIR
set -u
O=$1; PY=${PY:-python3}
run() {   # name, stored log, command...
  local n=$1 ref=$2; shift 2
  nice -n 10 "$@" > "$O/$n.log" 2>&1
  local rc=$?
  if cmp -s "$O/$n.log" "$ref"; then v="IDENTICAL to $ref"; else v="DIFFERS from $ref ($(diff "$O/$n.log" "$ref" | grep -c '^[<>]') lines)"; fi
  echo "$n: exit $rc; $v" | tee -a "$O/summary.txt"
}
run krawczyk_M5 logs/A_M2_krawczyk_M5_1e-10.log $PY certify_M2.py krawczyk --box=data/A_M2_box_M5_1e-10.json --shrink --hier
run hier_mutate_M5 logs/A_M2_hier_M5_1e-10_mutate.log $PY certify_M2.py krawczyk --box=data/A_M2_box_M5_1e-10.json --hier --mutate=hier
run d2check_M5 logs/A_M2_d2check_M5_1e-10.log $PY certify_M2.py d2check --box=data/A_M2_box_M5_1e-10.json --fd=data/A_M2_fd_M5.json
run d2check_M5_fd logs/A_M2_d2check_M5_1e-10_mutate_fd.log $PY certify_M2.py d2check --box=data/A_M2_box_M5_1e-10.json --fd=data/A_M2_fd_M5.json --mutate=fd
run controls_M5 logs/A_M2_controls_M5_1e-10.log $PY certify_M2.py controls --box=data/A_M2_box_M5_1e-10.json
run krawczyk_M3 logs/A_M2_krawczyk_M3_1e-8.log $PY certify_M2.py krawczyk --box=data/A_M2_box_M3_1e-8.json --shrink --reference=AM3
run krawczyk_M1 logs/A_M2_krawczyk_M1_1e-6.log $PY certify_M2.py krawczyk --box=data/A_M2_box_M1_1e-6.json --shrink --reference=thmA1
run selftest logs/A_M2_selftest.log $PY certify_M2_lohner.py selftest
run selftest_lin2 logs/A_M2_selftest_mutate_lin2.log $PY certify_M2_lohner.py selftest --mutate=lin2
echo "done $(date -u '+%H:%M:%S')" >> "$O/summary.txt"
