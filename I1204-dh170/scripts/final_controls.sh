#!/bin/bash
# C1, C2 (and their controls) then C3-C6 on the final code, in order
cd "$(dirname "$0")"
PY=~/Source/choptuik-1169-bump-venv/bin/python
for s in "c1.py:c1" "c1.py --mutate=flip:c1_flip" "c2.py:c2" "c2.py --mutate=shift:c2_shift"; do
  set -- ${s%%:*}; tag=${s##*:}
  nice -n 10 $PY -I "$@" > $tag.log 2>&1; echo "$tag exit $?" >> final_controls.status
done
nice -n 10 $PY -I controls.py > controls_final.out 2>&1; echo "controls exit $?" >> final_controls.status
echo done >> final_controls.status
