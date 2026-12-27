#!/bin/bash
C=/home/nathan/Source/choptuik-1331rates/solver/rt/data/rt_modes.csv
cd /home/nathan/Source/out-1331rates
IM=0.1315 bash ell.sh states/s20_M32.rts e20p32 0.381 0.02 0.02 16 3 $C
bash ell.sh states/s20_M32.rts e20r32 0.4727 0.015 0.015 16 3 $C
IM=0.06 bash ell.sh states/s20_M32.rts e20c32 0.286 0.02 0.02 16 3 $C
echo ALLDONE
