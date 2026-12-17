#!/bin/sh
# I434-mac C4: compare the before and after outputs. The JSON must be identical byte for byte (cmp). The log and stdout
# carry each node's wall time ("[27s]"), so they are compared with that removed. --mutate=digit changes one digit of
# the after JSON in a copy first; then the check must fail. Exits 0 when everything matches, 1 otherwise.
# An optional first argument names the after directory (default c4_after).
cd "$(dirname "$0")" || exit 1
A=c4_after
case "$1" in c4_*) A=$1; shift;; esac
if [ "$1" = "--mutate=digit" ]; then
  mkdir -p c4_mutated && cp $A/* c4_mutated/ && A=c4_mutated
  sed -i '' -e '0,/"re": 13\.4/s//"re": 13.5/' -e '1,/"re": 13\.4/s/"re": 13\.4/"re": 13.5/' c4_mutated/kummer_seed1.json
fi
rc=0
for f in kummer_seed1.json arc_noise0_seed1.json; do
  if cmp -s c4_before/$f $A/$f; then echo "$f: identical"; else echo "$f: DIFFERS"; rc=1; fi
done
for f in kummer_seed1.log arc_noise0_seed1.log kummer_seed1_stdout.txt arc_noise0_seed1_stdout.txt; do
  if sed -E 's/ \[[0-9]+s\]$//' c4_before/$f | cmp -s - "$(sed -E 's/ \[[0-9]+s\]$//' $A/$f > /tmp/c4_$$ && echo /tmp/c4_$$)"; then
    echo "$f: identical apart from wall times"; else echo "$f: DIFFERS"; rc=1; fi
done
echo "C4: $([ $rc = 0 ] && echo 'unchanged' || echo 'CHANGED')"
exit $rc
