#!/bin/bash
# vectors of solution 2's three growing modes at D 12, M 32, by small Beyn ellipses about their rates
cd /home/nathan/Source/out-1331rates
C=/home/nathan/Source/choptuik-1331rates/solver/rt/data/rt_modes.csv
for p in "m1 0.3151286116" "m2 0.4732563258" "m3 0.6492558159"; do
  set -- $p
  IM=0 TH=${TH:-2} bash ell1.sh states/n12_M32.rts f12$1 $2 0.012 0.012 16 2 $C
done
echo START12DONE
