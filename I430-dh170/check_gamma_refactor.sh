#!/bin/bash
# Byte-identity check of hp/gamma_compare.py before and after the fit_lam() extraction (#430).
# usage: cd hp && bash <raw>/check_gamma_refactor.sh <before.txt> <after.txt>
# The "before" file was made with the unrefactored script at e4feca89. Mutation controls: two edits of the
# refactored file (the 3e-11 floor, the number of powers of the fixed fit); each must make the output differ.
set -u
PY=~/Source/choptuik-large-d/.venv/bin/python
BEFORE=$1; AFTER=$2
D="data/gamma_dd.jsonl data/local/gamma_dd.jsonl"
nice -n 10 $PY gamma_compare.py $D > "$AFTER" 2>&1
if cmp "$BEFORE" "$AFTER"; then echo "PASS refactored output byte-identical ($(wc -l < "$AFTER") lines, sha256 $(sha256sum < "$AFTER" | cut -c1-16))"; rc=0; else echo "FAIL output differs"; rc=1; fi
for mut in "s/, 3e-11)/, 3e-10)/" "s/for p in range(1, k + 2)\]/for p in range(1, k + 1)]/"; do
  sed "$mut" gamma_compare.py > gamma_compare_mut.py
  if cmp -s gamma_compare.py gamma_compare_mut.py; then echo "CONTROL BROKEN: mutation '$mut' changed nothing"; rc=1; continue; fi
  nice -n 10 $PY gamma_compare_mut.py $D > "$AFTER.mut" 2>&1
  if cmp -s "$BEFORE" "$AFTER.mut"; then echo "CONTROL FAILED TO FIRE: '$mut'"; rc=1; else echo "control fired as required: '$mut' ($(diff "$BEFORE" "$AFTER.mut" | grep -c '^>') lines differ)"; fi
  rm -f gamma_compare_mut.py "$AFTER.mut"
done
exit $rc
