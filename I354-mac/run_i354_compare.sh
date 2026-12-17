#!/bin/bash
# After the review's own results were committed: the certificate's own commands, then compare.py and its control.
# Usage: CODE=<choptuik-large-d checkout> PY=<python with mpmath and python-flint> bash run_i354_compare.sh
set -u
OUT=$(cd "$(dirname "$0")" && pwd)
cd "$CODE/solver/proof"
: > "$OUT/cert_exit_codes.txt"
for spec in "rho0.75|--rho=0.75" "rho1.05|--rho=1.05" "lc_rho1.05|--gauge=lc --rho=1.05" "mutate_m0|--mutate=m0"; do
  n=${spec%%|*}; a=${spec#*|}
  nice -n 10 "$PY" b3_gevrey_certificate.py $a > "$OUT/cert_$n.log" 2>&1
  echo "b3_gevrey_certificate.py $a exit $?" >> "$OUT/cert_exit_codes.txt"
  cmp -s "b3_gevrey_certificate_$n.log" "$OUT/cert_$n.log" && echo "  identical to the committed log" >> "$OUT/cert_exit_codes.txt"
done
cd "$CODE/solver/proof/review_354"
nice -n 10 "$PY" compare.py > "$OUT/compare_all.log" 2>&1
echo "compare.py exit $?" > "$OUT/compare_exit_codes.txt"
nice -n 10 "$PY" compare.py --config=centre1.05 --mutate=widen > "$OUT/compare_mutate_widen_centre1.05.log" 2>&1
echo "compare.py --config=centre1.05 --mutate=widen exit $?" >> "$OUT/compare_exit_codes.txt"
