#!/bin/bash
cd ~/Source/i1191-dh370-work/k6
T=~/Source/choptuik-1191-run
./pfull.sh $T run 19 && ./ds.sh $T run 19
echo done > laneA.done
