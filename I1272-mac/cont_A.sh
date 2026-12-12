#!/bin/bash
# continue S_3 = 0 at fixed A in w from the solved w 1.10 point up to 1.20 in steps of 0.0025; one log per point
S=<scratch>
A=$1
cd $HOME/Source/choptuik-large-d/solver/inner_stokes || exit 2
X=$(grep "level 3 it" $S/grid/A${A}_w1.10.log | tail -1 | sed -E 's/.*x \[[^,]+, [^,]+, ([^,]+), ([^]]+)\].*/\1,\2/')
for i in $(seq 1 40); do
  w=$(python3 -c "print(f'{1.10 + 0.0025 * $i:.4f}')")
  L=$(timeout 300 nice -n 10 $HOME/Source/venv-md720/bin/python -u hier.py 3 $A $w --fixA --x=$X --procs 1 2>&1)
  echo "$L" > $S/grid/A${A}_w${w}.log
  r3=$(echo "$L" | grep "F_3/F_1" | sed -E 's/.*r_3 //')
  N=$(echo "$L" | grep "level 3 it" | tail -1 | sed -E 's/.*x \[[^,]+, [^,]+, ([^,]+), ([^]]+)\].*/\1,\2/')
  case "$r3" in *e-0[4-9]|*e-1[0-9]) X=$N;; *) echo "A $A: S_3 lost at w $w (r_3 $r3)"; exit 1;; esac
done
echo "A $A: reached w 1.20"
