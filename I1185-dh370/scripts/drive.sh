#!/bin/bash
cd ~/Source/i1185-dh370-work
B=~/Source/choptuik-1185r; M=~/Source/choptuik-1185m
for K in 22 20; do
  ./chain.sh $M main $K > main_k$K.chain.log 2>&1 &
  ./chain.sh $B final $K > final_k$K.chain.log 2>&1 &
  wait
done
echo done > drive.done
