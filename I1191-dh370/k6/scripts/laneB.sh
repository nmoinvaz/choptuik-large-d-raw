#!/bin/bash
cd ~/Source/i1191-dh370-work/k6
T=~/Source/choptuik-1191-run
for K in 19 21 20 22; do ./chainK.sh $T run $K; done
echo done > laneB.done
